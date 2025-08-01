from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet, TeamViewSet, TournamentViewSet, MatchViewSet,
    home, user_login, user_register, user_logout, profile,
    team_list, team_detail, create_team, join_team, leave_team,
    tournament_list, tournament_detail, register_tournament,
    match_list, match_detail
)

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'teams', TeamViewSet)
router.register(r'tournaments', TournamentViewSet)
router.register(r'matches', MatchViewSet)

urlpatterns = [
    # API URLs
    path('api/', include(router.urls)),
    
    # Template URLs
    path('', home, name='home'),
    path('login/', user_login, name='login'),
    path('register/', user_register, name='register'),
    path('logout/', user_logout, name='logout'),
    path('profile/', profile, name='profile'),
    
    # Team URLs
    path('teams/', team_list, name='team_list'),
    path('teams/create/', create_team, name='create_team'),
    path('teams/<int:team_id>/', team_detail, name='team_detail'),
    path('teams/<int:team_id>/join/', join_team, name='join_team'),
    path('teams/<int:team_id>/leave/', leave_team, name='leave_team'),
    
    # Tournament URLs
    path('tournaments/', tournament_list, name='tournament_list'),
    path('tournaments/<int:tournament_id>/', tournament_detail, name='tournament_detail'),
    path('tournaments/<int:tournament_id>/register/', register_tournament, name='register_tournament'),
    
    # Match URLs
    path('matches/', match_list, name='match_list'),
    path('matches/<int:match_id>/', match_detail, name='match_detail'),
]
