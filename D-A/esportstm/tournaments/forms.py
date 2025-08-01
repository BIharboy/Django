from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Team, TournamentRegistration

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'bio', 'profile_picture', 'date_of_birth', 'phone_number')
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ('name', 'tag', 'description', 'logo')
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class TournamentRegistrationForm(forms.ModelForm):
    class Meta:
        model = TournamentRegistration
        fields = ('team',) 