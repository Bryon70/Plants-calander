from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Poultry  # Adjust to import the actual Poultry model

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email Address')

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        help_texts = {
            'username': 'Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.',
            'email': 'Required. Enter a valid email address.',
            'password1': 'Your password can’t be too similar to your other personal information.',
            'password2': 'Enter the same password as before, for verification.',
        }

class SignInForm(AuthenticationForm):
    username = forms.CharField(label='Username')
    password = forms.CharField(label='Password', widget=forms.PasswordInput)

class PoultryForm(forms.ModelForm):
    class Meta:
        model = Poultry  # Use the actual model here
        fields = ["breed", "feed", "white_eggs", "brown_eggs", "cracked_eggs", "quantity", "image"]
        help_texts = {
            'breed': 'Enter the breed of the poultry.',
            'feed': 'Enter the amount of feed (in kg or appropriate unit).',
            'white_eggs': 'Enter the number of white eggs produced.',
            'brown_eggs': 'Enter the number of brown eggs produced.',
            'cracked_eggs': 'Enter the number of cracked eggs produced.',
            'quantity': 'Enter the total number of birds.',
            'image': 'Upload an image of the poultry (optional).',
        }
