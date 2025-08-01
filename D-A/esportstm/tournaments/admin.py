
from django.contrib import admin
from .models import User, Team, Tournament, Match, TournamentRegistration

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'is_player', 'created_at']
    search_fields = ['username', 'email']
    list_filter = ['is_player', 'created_at']

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['name', 'tag', 'leader', 'created_at']
    search_fields = ['name', 'tag']
    list_filter = ['created_at']

@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ['name', 'status', 'start_date', 'end_date', 'max_teams']
    search_fields = ['name']
    list_filter = ['status', 'start_date']

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['tournament', 'team1', 'team2', 'status', 'scheduled_time']
    search_fields = ['tournament__name', 'team1__name', 'team2__name']
    list_filter = ['status', 'tournament']

@admin.register(TournamentRegistration)
class TournamentRegistrationAdmin(admin.ModelAdmin):
    list_display = ['tournament', 'team', 'registered_at', 'is_approved']
    search_fields = ['tournament__name', 'team__name']
    list_filter = ['is_approved']

