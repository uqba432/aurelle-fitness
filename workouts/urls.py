
from django.urls import path
from . import views

app_name = 'workouts'

urlpatterns = [
    # Workouts
    path('', views.workout_list, name='list'),
    path('<int:pk>/', views.workout_detail, name='detail'),

    # Trainers
    path('trainers/', views.trainer_list, name='trainer_list'),
    path('trainers/<int:pk>/', views.trainer_detail, name='trainer_detail'),
]
