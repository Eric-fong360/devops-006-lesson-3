from django.urls import path

from . import views

urlpatterns = [
    path("", views.login_view, name="home"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
    # Placeholders for links used by the login template.
    path(
        "announcements/",
        views.public_announcement_list,
        name="public_announcement_list",
    ),
    path(
        "officials/self-update/",
        views.official_self_update,
        name="official_self_update",
    ),
    path(
        "staff/register/",
        views.staff_register_verify,
        name="staff_register_verify",
    ),
]
