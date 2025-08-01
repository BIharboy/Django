from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework import viewsets
from .models import User, Team, Tournament, Match, TournamentRegistration
from .serializers import UserSerializer, TeamSerializer, TournamentSerializer, MatchSerializer
from .forms import UserRegistrationForm, UserProfileForm, TeamForm, TournamentRegistrationForm

# API ViewSets
class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet for User model.
    
    Provides CRUD operations for user management.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer

class TeamViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Team model.
    
    Provides CRUD operations for team management.
    """
    queryset = Team.objects.all()
    serializer_class = TeamSerializer

class TournamentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Tournament model.
    
    Provides CRUD operations for tournament management.
    """
    queryset = Tournament.objects.all()
    serializer_class = TournamentSerializer

class MatchViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Match model.
    
    Provides CRUD operations for match management.
    """
    queryset = Match.objects.all()
    serializer_class = MatchSerializer

# Template Views - Player UI
def home(request):
    tournaments = Tournament.objects.filter(status='upcoming')[:6]
    recent_matches = Match.objects.filter(status='completed').order_by('-created_at')[:5]
    context = {
        'tournaments': tournaments,
        'recent_matches': recent_matches,
    }
    return render(request, 'tournaments/home.html', context)

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'tournaments/login.html')

def user_register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:
        form = UserRegistrationForm()
    return render(request, 'tournaments/register.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')

@login_required
def profile(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)
    
    user_teams = request.user.teams.all()
    user_led_teams = request.user.led_teams.all()
    
    context = {
        'form': form,
        'user_teams': user_teams,
        'user_led_teams': user_led_teams,
    }
    return render(request, 'tournaments/profile.html', context)

def team_list(request):
    teams = Team.objects.all()
    return render(request, 'tournaments/team_list.html', {'teams': teams})

@login_required
def team_detail(request, team_id):
    team = get_object_or_404(Team, id=team_id)
    team_matches = Match.objects.filter(
        team1=team
    ) | Match.objects.filter(
        team2=team
    ).order_by('-scheduled_time')
    
    context = {
        'team': team,
        'team_matches': team_matches,
    }
    return render(request, 'tournaments/team_detail.html', context)

@login_required
def create_team(request):
    if request.method == 'POST':
        form = TeamForm(request.POST, request.FILES)
        if form.is_valid():
            team = form.save(commit=False)
            team.leader = request.user
            team.save()
            team.members.add(request.user)
            messages.success(request, f'Team "{team.name}" created successfully!')
            return redirect('team_detail', team_id=team.id)
    else:
        form = TeamForm()
    
    return render(request, 'tournaments/create_team.html', {'form': form})

@login_required
def join_team(request, team_id):
    team = get_object_or_404(Team, id=team_id)
    if request.user not in team.members.all():
        team.members.add(request.user)
        messages.success(request, f'You have joined {team.name}!')
    else:
        messages.info(request, 'You are already a member of this team.')
    return redirect('team_detail', team_id=team.id)

@login_required
def leave_team(request, team_id):
    team = get_object_or_404(Team, id=team_id)
    if request.user in team.members.all() and request.user != team.leader:
        team.members.remove(request.user)
        messages.success(request, f'You have left {team.name}.')
    else:
        messages.error(request, 'You cannot leave this team.')
    return redirect('team_detail', team_id=team.id)

def tournament_list(request):
    tournaments = Tournament.objects.all().order_by('-created_at')
    return render(request, 'tournaments/tournament_list.html', {'tournaments': tournaments})

def tournament_detail(request, tournament_id):
    tournament = get_object_or_404(Tournament, id=tournament_id)
    registrations = tournament.registrations.all()
    matches = tournament.matches.all().order_by('round_number', 'scheduled_time')
    
    context = {
        'tournament': tournament,
        'registrations': registrations,
        'matches': matches,
    }
    return render(request, 'tournaments/tournament_detail.html', context)

@login_required
def register_tournament(request, tournament_id):
    tournament = get_object_or_404(Tournament, id=tournament_id)
    user_teams = request.user.teams.all()
    
    if request.method == 'POST':
        form = TournamentRegistrationForm(request.POST)
        if form.is_valid():
            team = form.cleaned_data['team']
            if team in user_teams:
                registration, created = TournamentRegistration.objects.get_or_create(
                    tournament=tournament,
                    team=team
                )
                if created:
                    messages.success(request, f'{team.name} registered for {tournament.name}!')
                else:
                    messages.info(request, f'{team.name} is already registered for this tournament.')
            else:
                messages.error(request, 'You can only register teams you are a member of.')
            return redirect('tournament_detail', tournament_id=tournament.id)
    else:
        form = TournamentRegistrationForm()
        form.fields['team'].queryset = user_teams
    
    context = {
        'tournament': tournament,
        'form': form,
        'user_teams': user_teams,
    }
    return render(request, 'tournaments/register_tournament.html', context)

def match_list(request):
    matches = Match.objects.all().order_by('-scheduled_time')
    return render(request, 'tournaments/match_list.html', {'matches': matches})

def match_detail(request, match_id):
    match = get_object_or_404(Match, id=match_id)
    return render(request, 'tournaments/match_detail.html', {'match': match})

