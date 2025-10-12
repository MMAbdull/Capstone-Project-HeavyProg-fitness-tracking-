from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import WorkoutForms
from .models import Workout , Exercise ,WorkoutExercises


#------------------Home----------------#
def home(request):
    return render(request,'Homepage.html')







