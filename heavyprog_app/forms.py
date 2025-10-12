from django import forms
from .models import Workout


class WorkoutForms(forms.ModelForm):
    fields = ['name', 'date', 'duration', 'workout_type', 'difficulty', 'notes', 'completed']
    widgets = {
        'date': forms.DateInput(attrs={'type': 'date'}),
        'notes': forms.Textarea(attrs={'rows': 3}),
    }

