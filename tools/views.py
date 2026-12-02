from django.shortcuts import render


def bmi_calculator(request):
    return render(request, 'tools/bmi_calculator.html')


def calorie_calculator(request):
    return render(request, 'tools/calorie_calculator.html')