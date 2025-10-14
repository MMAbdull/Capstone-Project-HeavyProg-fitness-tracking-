from django import forms
from django.contrib.auth.models import User
from .models import Workout ,Exercise, WorkoutExercises

class WorkoutForms(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['workout_type', 'difficulty', 'duration'] 

class ExerciseForms(forms.ModelForm):
    class Meta:
        model = Exercise
        fields = ['name', 'description']  

class WorkoutExerciseForms(forms.ModelForm):
    class Meta:
        model = WorkoutExercises
        fields = ['workout', 'exercise', 'sets', 'reps'] 