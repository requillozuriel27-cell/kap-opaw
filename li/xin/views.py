
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .forms import LoginForm
from .models import Profile


def home(request):
    return render(request, "home.html")


def user_login(request):
    form = LoginForm()
    error = ""

    if request.method == "POST":

        form = LoginForm(request.POST)
        role = request.POST.get("role")

        if form.is_valid():

            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(request, username=username, password=password)

            if not user:
                user = User.objects.create_user(username=username, password=password)
                Profile.objects.create(user=user, role=role)

            login(request, user)

            request.session["just_logged_in"] = True

            if role == "dealer":
                return redirect("dealer_dashboard")
            else:
                return redirect("user_dashboard")

    return render(request, "login.html", {"form": form})


@login_required
def dealer_dashboard(request):
    return render(request, "dealer_dashboard.html")


@login_required
def user_dashboard(request):
    return render(request, "user_dashboard.html")


def logout_view(request):
    logout(request)
    return redirect("home")