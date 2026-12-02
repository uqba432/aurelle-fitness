from django.urls import path
from . import views

app_name = 'tools'

urlpatterns = [
    path('bmi/', views.bmi_calculator, name='bmi'),
    path('calorie-calculator/', views.calorie_calculator, name='calorie'),
]