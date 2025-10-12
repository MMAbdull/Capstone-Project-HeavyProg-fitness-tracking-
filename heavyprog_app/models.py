from django.core.validators import MinValueValidator
from django.db import models
from django.contrib.auth.models import User


class Workout(models.Model):
    WORKOUT_TYPES = [
        ('Cardio', 'Cardio'),
        ('Strength', 'Strength'),
        ('Flexibility', 'Flexibility'),
        ('Sports', 'Sports'),
        ('Other', 'Other'),
    ]
    
    DIFFICULTY_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workouts')
    name = models.CharField(max_length=150)
    date = models.DateField()
    duration = models.IntegerField(validators=[MinValueValidator(1)])  # minutes
    workout_type = models.CharField(max_length=100, choices=WORKOUT_TYPES)
    difficulty = models.CharField(max_length=100, choices=DIFFICULTY_CHOICES, default="Intermediate")
    notes = models.TextField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.date}"


class Exercise(models.Model):
    MUSCLE_GROUP = [
        ('Chest', 'Chest'),
        ('Back', 'Back'),
        ('Shoulders', 'Shoulders'),
        ('Biceps', 'Biceps'),
        ('Triceps', 'Triceps'),
        ('Forearms', 'Forearms'),
        ('Legs', 'Legs'),
        ('Quads', 'Quads'),
        ('Hamstrings', 'Hamstrings'),
        ('Glutes', 'Glutes'),
        ('Calves', 'Calves'),
        ('Abs', 'Abs'),
        ('Cardio', 'Cardio'),
        ('Other', 'Other'),
    ]

    DIFFICULTY_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]
    
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    muscle_group = models.CharField(max_length=50, choices=MUSCLE_GROUP)
    difficulty = models.CharField(max_length=50, choices=DIFFICULTY_CHOICES, default='Beginner')
    created_at = models.DateTimeField(auto_now_add=True)  

    def __str__(self):
        return f"{self.name} - {self.muscle_group}"


class WorkoutExercises(models.Model):
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE, related_name='exercises')
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)
    sets = models.IntegerField()
    reps = models.IntegerField()
    weight = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True,help_text="weight in lbs or kg")
    notes = models.TextField(blank=True , null=True)
    order = models.IntegerField(default=1)  
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.exercise.name} - {self.sets}x{self.reps}"
    
    class Meta:
        ordering = ['order']