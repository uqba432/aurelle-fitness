
from django.contrib import admin
from .models import Program, ProgramDay


class ProgramDayInline(admin.TabularInline):
    model = ProgramDay
    extra = 1


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'duration_weeks',
        'level',
        'is_featured',
        'created_at',
    )

    list_filter = (
        'level',
        'is_featured',
    )

    search_fields = (
        'title',
        'description',
    )

    list_editable = (
        'is_featured',
    )

    inlines = [ProgramDayInline]


@admin.register(ProgramDay)
class ProgramDayAdmin(admin.ModelAdmin):
    list_display = (
        'program',
        'day_number',
        'title',
        'workout',
    )

    list_filter = (
        'program',
    )

    search_fields = (
        'title',
        'program__title',
    )
