from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('add-task/', views.TaskCreateView.as_view(), name='add-task'),
    path('task-update/<int:pk>/', views.TaskUpdateView.as_view(), name='task-update'),
    path('task-delete/<int:pk>/', views.TaskDeleteView.as_view(), name='task-delete'),
    path('task-delete-confirm/<int:pk>/', views.TaskDeleteConfirmationView.as_view(), name='task-delete-confirm'),
]
