from rest_framework import serializers
from .models import User, Team, Tournament, Match

class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for User model.
    
    Provides user information including username, email, and player status.
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'is_player', 'first_name', 'last_name']

class TeamSerializer(serializers.ModelSerializer):
    """
    Serializer for Team model.
    
    Provides team information including name, tag, description, and members.
    """
    class Meta:
        model = Team
        fields = ['id', 'name', 'tag', 'description', 'leader', 'members', 'created_at']

class TournamentSerializer(serializers.ModelSerializer):
    """
    Serializer for Tournament model.
    
    Provides tournament information including name, dates, status, and prize pool.
    """
    class Meta:
        model = Tournament
        fields = ['id', 'name', 'description', 'start_date', 'end_date', 'status', 'max_teams', 'prize_pool']

class MatchSerializer(serializers.ModelSerializer):
    """
    Serializer for Match model.
    
    Provides match information including teams, scores, and scheduling details.
    """
    class Meta:
        model = Match
        fields = ['id', 'tournament', 'team1', 'team2', 'scheduled_time', 'status', 'team1_score', 'team2_score', 'winner', 'round_number']

