from django.urls import path
from . import views

urlpatterns = [

    path("", views.home, name="home"),

    path("signup/", views.signup_view, name="signup"),

    path("login/", views.login_view, name="login"),

    path("profile/", views.profile_view, name="profile"),

    path("workshops/", views.workshop_list, name="workshop_list"),

    path(
        "workshop/<int:pk>/",
        views.workshop_detail,
        name="workshop_detail"
    ),

    path(
        "workshop/create/",
        views.workshop_create,
        name="workshop_create"
    ),

    path(
        "workshop/<int:pk>/update/",
        views.workshop_update,
        name="workshop_update"
    ),

    path(
        "workshop/<int:pk>/delete/",
        views.workshop_delete,
        name="workshop_delete"
    ),

    path(
        "proposal/create/",
        views.proposal_create,
        name="proposal_create"
    ),

    path(
        "proposals/",
        views.proposal_list,
        name="proposal_list"
    ),
]