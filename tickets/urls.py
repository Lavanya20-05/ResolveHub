
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'register/',
        views.register_view,
        name='register'
    ),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path(
        'tickets/create/',
        views.create_ticket,
        name='create_ticket'
    ),

    path(
        'tickets/<int:pk>/',
        views.ticket_detail,
        name='ticket_detail'
    ),

    path(
        'tickets/<int:pk>/edit/',
        views.edit_ticket,
        name='edit_ticket'
    ),

    path(
        'tickets/<int:pk>/delete/',
        views.delete_ticket,
        name='delete_ticket'
    ),

    path(
        'tickets/<int:pk>/status/',
        views.update_status,
        name='update_status'
    ),
]