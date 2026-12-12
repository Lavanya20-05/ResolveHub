
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Ticket


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2'
        ]


class TicketForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = [
            'department',
            'title',
            'description',
            'category',
            'priority'
        ]

        widgets = {
            'description': forms.Textarea(attrs={'rows': 4})
        }


class TicketUpdateForm(forms.ModelForm):

    class Meta:
        model = Ticket
        fields = [
            'status',
            'resolution_note'
        ]

        widgets = {
            'resolution_note': forms.Textarea(attrs={'rows': 4})
        }
