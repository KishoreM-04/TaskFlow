from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('',          views.login_view,   name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/',   views.logout_view,  name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard,   name='dashboard'),

    # Tasks
    path('tasks/new/',                  views.task_create,        name='task_create'),
    path('tasks/<int:pk>/edit/',        views.task_edit,          name='task_edit'),
    path('tasks/<int:pk>/delete/',      views.task_delete,        name='task_delete'),
    path('tasks/<int:pk>/status/',      views.task_update_status, name='task_update_status'),
]
