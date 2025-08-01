from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from tournaments.models import User, Team, Tournament, Match, TournamentRegistration
from django.contrib.auth.hashers import make_password

class Command(BaseCommand):
    help = 'Create sample data for the esports tournament manager'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create sample users
        users = []
        for i in range(1, 6):
            user, created = User.objects.get_or_create(
                username=f'player{i}',
                defaults={
                    'email': f'player{i}@example.com',
                    'password': make_password('password123'),
                    'first_name': f'Player{i}',
                    'last_name': 'Gamer',
                }
            )
            users.append(user)
            if created:
                self.stdout.write(f'Created user: {user.username}')
        
        # Create sample teams
        teams = []
        team_data = [
            {'name': 'Dragon Warriors', 'tag': 'DRAGON'},
            {'name': 'Phoenix Rising', 'tag': 'PHOENIX'},
            {'name': 'Thunder Strikers', 'tag': 'THUNDER'},
            {'name': 'Shadow Hunters', 'tag': 'SHADOW'},
        ]
        
        for i, team_info in enumerate(team_data):
            team, created = Team.objects.get_or_create(
                name=team_info['name'],
                defaults={
                    'tag': team_info['tag'],
                    'leader': users[i % len(users)],
                }
            )
            if created:
                team.members.add(users[i % len(users)])
                teams.append(team)
                self.stdout.write(f'Created team: {team.name}')
        
        # Create sample tournaments
        tournaments = []
        tournament_data = [
            {
                'name': 'Spring Championship 2024',
                'description': 'The biggest tournament of the spring season',
                'start_date': timezone.now() + timedelta(days=30),
                'end_date': timezone.now() + timedelta(days=35),
                'max_teams': 8,
                'prize_pool': 10000,
                'status': 'upcoming'
            },
            {
                'name': 'Summer Showdown',
                'description': 'Hot competition under the summer sun',
                'start_date': timezone.now() + timedelta(days=60),
                'end_date': timezone.now() + timedelta(days=65),
                'max_teams': 16,
                'prize_pool': 15000,
                'status': 'upcoming'
            }
        ]
        
        for tournament_info in tournament_data:
            tournament, created = Tournament.objects.get_or_create(
                name=tournament_info['name'],
                defaults=tournament_info
            )
            if created:
                tournaments.append(tournament)
                self.stdout.write(f'Created tournament: {tournament.name}')
        
        # Register teams for tournaments
        for tournament in tournaments:
            for team in teams:
                registration, created = TournamentRegistration.objects.get_or_create(
                    tournament=tournament,
                    team=team
                )
                if created:
                    self.stdout.write(f'Registered {team.name} for {tournament.name}')
        
        # Create sample matches
        if len(teams) >= 2 and len(tournaments) > 0:
            tournament = tournaments[0]
            
            match_data = [
                {
                    'team1': teams[0],
                    'team2': teams[1],
                    'tournament': tournament,
                    'scheduled_time': timezone.now() + timedelta(days=32, hours=14),
                    'status': 'scheduled',
                    'round_number': 1
                },
                {
                    'team1': teams[2],
                    'team2': teams[3],
                    'tournament': tournament,
                    'scheduled_time': timezone.now() + timedelta(days=32, hours=16),
                    'status': 'scheduled',
                    'round_number': 1
                }
            ]
            
            for match_info in match_data:
                match, created = Match.objects.get_or_create(
                    team1=match_info['team1'],
                    team2=match_info['team2'],
                    tournament=match_info['tournament'],
                    scheduled_time=match_info['scheduled_time'],
                    defaults=match_info
                )
                if created:
                    self.stdout.write(f'Created match: {match.team1.name} vs {match.team2.name}')
        
        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))
        self.stdout.write('You can now log in with any of these accounts:')
        for user in users:
            self.stdout.write(f'  Username: {user.username}, Password: password123') 