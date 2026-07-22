from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    
    path("article/<int:pk>/", views.article_detail, name="article_detail"),

    path(
        "login/",
        LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login",
    ),

    path(
        "logout/",
        LogoutView.as_view(),
        name="logout",
    ),

    path("dashboard/", views.dashboard, name="dashboard"),

    path(
        "dashboard/create/",
        views.article_create,
        name="article_create",
    ),

    path(
        "dashboard/update/<int:pk>/",
        views.article_update,
        name="article_update",
    ),

    path(
        "dashboard/delete/<int:pk>/",
        views.article_delete,
        name="article_delete",
    ),
]