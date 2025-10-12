from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import WorkoutForms
from .models import Workout , Exercise ,WorkoutExercises
from datetime import date



#------------------Home----------------#
def home(request):
    return render(request,'Homepage.html')

#--------------WORKOUT CRUD-----------#

def workout_index(request):
    workout = Workout.objects.filter(user=request.user)
    return render(request, 'workouts-templates/index.html', {'workout': workout})


def workout_detail(request,workout_id):
    workout = Workout.objects.get(id=workout_id,user=request.user)
    return render(request,'workouts-templates/detail.html',{'workout':workout})


def workout_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        date_input = request.POST.get('date')
        duration = request.POST.get('duration')
        workout_type = request.POST.get('workout_type')
        difficulty = request.POST.get('difficulty')
        notes = request.POST.get('notes')
        completed = request.POST.get('completed') == 'on'

        Workout.objects.create(
            user = request.user,
            name = name,
            date = date_input,
            duration = duration,
            workout_type = workout_type,
            difficulty = difficulty,
            notes = notes,
            completed = completed
        )
        return redirect('workout-index')
    return render(request,'workouts-templates/create.html',{'today': date.today().isoformat()})



def workout_update(request,workout_id):
    workout = Workout.objects.get(id=workout_id,user=request.user)

    if request.method == 'POST':
        workout.name = request.POST.get('name')
        #workout.date = request.POST.get('date')
        workout.duration = request.POST.get('duration')
        workout.workout_type = request.POST.get('workout_type')
        workout.difficulty = request.POST.get('difficulty')
        workout.notes = request.POST.get('notes')
        workout.completed = request.POST.get('completed') == 'on'
        workout.save()
        return redirect('workout-detail',workout_id=workout.id)
    return render(request,'workouts-templates/update.html',{'workout':workout})


def workout_delete(request,workout_id):
    workout = Workout.objects.get(id=workout_id, user=request.user)
    if request.method == 'POST':
        workout.delete()
        return redirect('workout-index')
    return render(request,'workouts-templates/delete.html',{'workout':workout})




