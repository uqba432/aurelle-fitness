from django.db import models


class Equipment(models.Model):
    name = models.CharField(max_length=80, unique=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'equipment'

    def __str__(self):
        return self.name


class Trainer(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='trainers/', blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Workout(models.Model):
    ACTIVITY_CHOICES = [
        ('strength', 'Strength Training'),
        ('cardio', 'Cardio'),
        ('yoga', 'Yoga'),
        ('pilates', 'Pilates'),
        ('boxing', 'Boxing'),
    ]
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    title = models.CharField(max_length=150)
    description = models.TextField()
    instructions = models.TextField(
        blank=True,
        help_text='Har step nayi line mein likhein',
    )
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_CHOICES)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    duration_minutes = models.PositiveIntegerField()
    calories = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='workouts/', blank=True)
    video_url = models.URLField(blank=True)
    trainer = models.ForeignKey(
        Trainer, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='workouts',
    )
    equipment = models.ManyToManyField(Equipment, blank=True, related_name='workouts')
    is_featured = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title