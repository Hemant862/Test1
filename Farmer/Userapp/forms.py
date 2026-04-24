from .models import User
from django import forms
from django.contrib.auth.forms import UserCreationForm






class UserForm(UserCreationForm):
    # Use the choices defined in the Model to ensure they match perfectly
    role = forms.ChoiceField(
        choices=User.ROLE_CHOICES,
        widget=forms.RadioSelect,
        required=True
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "role")
