
from django.shortcuts import render, get_object_or_404
from .models import Workout, Equipment, Trainer


def workout_list(request):
    workouts = Workout.objects.select_related(
        'trainer'
    ).prefetch_related('equipment')

    # Activity filter
    selected_activity = request.GET.get('activity', '')

    if selected_activity:
        workouts = workouts.filter(
            activity_type=selected_activity
        )

    # Level filter
    selected_level = request.GET.get('level', '')

    if selected_level:
        workouts = workouts.filter(
            level=selected_level
        )

    # Duration filter
    selected_duration = request.GET.get('duration', '')

    if selected_duration == '10-20':
        workouts = workouts.filter(
            duration_minutes__gte=10,
            duration_minutes__lte=20
        )

    elif selected_duration == '20-30':
        workouts = workouts.filter(
            duration_minutes__gt=20,
            duration_minutes__lte=30
        )

    elif selected_duration == '30+':
        workouts = workouts.filter(
            duration_minutes__gt=30
        )

    # Equipment filter
    selected_equipment = request.GET.get('equipment', '')
    no_equipment = request.GET.get('no_equipment') == 'on'

    if no_equipment:
        workouts = workouts.filter(
            equipment__isnull=True
        )

    elif selected_equipment:
        workouts = workouts.filter(
            equipment__id=selected_equipment
        ).distinct()

    # Sorting
    selected_sort = request.GET.get('sort', 'recommended')

    if selected_sort == 'newest':
        workouts = workouts.order_by('-created_at')

    elif selected_sort == 'popular':
        workouts = workouts.order_by('-views')

    else:
        workouts = workouts.order_by(
            '-is_featured',
            '-created_at'
        )

    context = {
        'workouts': workouts,
        'result_count': workouts.count(),
        'activities': Workout.ACTIVITY_CHOICES,
        'selected_activity': selected_activity,
        'levels': Workout.LEVEL_CHOICES,
        'selected_level': selected_level,
        'selected_duration': selected_duration,
        'equipment_options': Equipment.objects.all(),
        'selected_equipment': selected_equipment,
        'no_equipment': no_equipment,
        'selected_sort': selected_sort,
    }

    return render(
        request,
        'workouts/workout_list.html',
        context
    )


def workout_detail(request, pk):
    workout = get_object_or_404(
        Workout.objects.select_related(
            'trainer'
        ).prefetch_related('equipment'),
        pk=pk
    )

    related_workouts = Workout.objects.filter(
        activity_type=workout.activity_type
    ).exclude(
        pk=workout.pk
    ).select_related('trainer')[:3]

    context = {
        'workout': workout,
        'related_workouts': related_workouts,
    }

    return render(
        request,
        'workouts/workout_detail.html',
        context
    )


# Trainers List Page
def trainer_list(request):
    trainers = Trainer.objects.all()

    context = {
        'trainers': trainers,
    }

    return render(
        request,
        'workouts/trainer_list.html',
        context
    )


# Trainer Detail Page
def trainer_detail(request, pk):
    trainer = get_object_or_404(
        Trainer.objects.prefetch_related('workouts'),
        pk=pk
    )

    context = {
        'trainer': trainer,
        'trainer_workouts': trainer.workouts.all(),
    }

    return render(
        request,
        'workouts/trainer_detail.html',
        context
    )
