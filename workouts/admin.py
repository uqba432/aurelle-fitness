from django.contrib import admin
from .models import Equipment, Trainer, Workout


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialization']
    search_fields = ['name']


@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ['title', 'activity_type', 'level', 'duration_minutes', 'trainer', 'is_featured']
    list_filter = ['activity_type', 'level', 'is_featured']
    search_fields = ['title', 'description']
    filter_horizontal = ['equipment']