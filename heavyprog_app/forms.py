from django import forms
from .models import Workout

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = [
            'name',
            'date',
            'duration',
            'workout_type',
            'difficulty',
            'notes',
            'completed',
        ]

        widgets = {

            'date':forms.DateTimeInput(attrs={'type':'date'}),
            'notes':forms.Textarea(attrs={'row':5}),

        }