# ==============================
# FILE: xin/forms.py
# PURPOSE: Handle Login Forms
# ==============================

from django import forms
from django.contrib.auth.models import User
from django import forms


class LoginForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)