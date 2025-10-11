from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ObjectDoesNotExist
from .models import Workout, Exercise , WorkoutExercises
from .forms import WorkoutForm
from django.urls import path

# Create your views here.
@login_required
def workout_list(request):
    workout = Workout.objects.filter(user=request.user).order_by('-date')
    context = {'workouts' : workout}
    return render(request,'workout-templates/workout_list.html',context)

@login_required
def workout_detail(request,pk):
    workout = Workout.objects.get(pk=pk,user=request.user)
    exercises = workout.exercises.all()
    context = {'workout' : workout , 'exercises' : exercises}
    return render(request,'workout-templates/workout_detail.html',context)

@login_required
def add_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
            return redirect('heavyprog_app:workout_list')
    else:
        form = WorkoutForm()

    return render(request,'workout-templates/workout_form.html',{'form':form})
        
@login_required
def workout_update(request,pk):
    workout = Workout.objects.get(pk=pk,user=request.user)
    if request.method == 'POST':
        form = WorkoutForm(request.POST,instance=workout)
        if form.is_valid():
            form.save()
            return redirect('heavyprog_app:workout_detail',pk=workout.pk)
    else:
        form = WorkoutForm(instance=workout)
    
    return render(request,'workout-templates/workout_form.html',{'form':form})
    

@login_required
def workout_delete(request,pk):
    workout = Workout.objects.get(pk=pk,user=request.user)
    if request.method == 'POST':
        workout.delete()
        return redirect('heavyprog_app:workout_list')
    return render(request,'workout-templates/workout_delete.html',{'workout':workout})


