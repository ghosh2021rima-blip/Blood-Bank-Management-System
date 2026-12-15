from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="bank/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("donate/", views.donate, name="donate"),
    path("request-blood/", views.make_request, name="make_request"),
    path("manage-requests/", views.manage_requests, name="manage_requests"),
    path("manage-requests/<int:pk>/<str:status>/", views.update_request, name="update_request"),
]
