

# =========================================
# FILE: xin/urls.py
# PURPOSE: App URL Routing
# =========================================

from django.urls import path
from . import views

urlpatterns = [

    path("", views.home, name="home"),

    path("login/", views.user_login, name="login"),

    path("user-dashboard/", views.user_dashboard, name="user_dashboard"),

    path("dealer-dashboard/", views.dealer_dashboard, name="dealer_dashboard"),

    path("logout/", views.logout_view, name="logout"),

    

]