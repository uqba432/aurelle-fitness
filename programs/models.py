
from django.db import models
from workouts.models import Workout


class Program(models.Model):

    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    title = models.CharField(max_length=150)
    description = models.TextField()
    duration_weeks = models.PositiveIntegerField(default=4)
    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default='beginner'
    )
    image = models.ImageField(
        upload_to='programs/',
        blank=True
    )
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class ProgramDay(models.Model):

    program = models.ForeignKey(
        Program,
        on_delete=models.CASCADE,
        related_name='days'
    )
    day_number = models.PositiveIntegerField()
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    workout = models.ForeignKey(
        Workout,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='program_days'
    )

    class Meta:
        ordering = ['day_number']
        unique_together = ['program', 'day_number']

    def __str__(self):
        return f"{self.program.title} - Day {self.day_number}"
