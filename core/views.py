
from django.shortcuts import render
from workouts.models import Workout, Trainer


def home(request):
    featured = Workout.objects.filter(
        is_featured=True
    ).select_related('trainer')[:4]

    context = {
        'featured': featured,
        'workout_count': Workout.objects.count(),
        'trainer_count': Trainer.objects.count(),
    }

    return render(request, 'home.html', context)
