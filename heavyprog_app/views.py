from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import WorkoutForms
from .models import Workout , Exercise ,WorkoutExercises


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
        date = request.POST.get('date')
        duration = request.POST.get('duration')
        workout_type = request.POST.get('workout_type')
        difficulty = request.POST.get('difficulty')
        notes = request.POST.get('notes')
        completed = request.POST.get('completed')

        Workout.objects.create(
            user = request.user,
            name = name,
            date = date,
            duration = duration,
            workout_type = workout_type,
            difficulty = difficulty,
            notes = notes,
            completed = completed,
        )
        return redirect('workout_index')
    return render(request,'workout-templates/create.html')



def workout_update(request,workout_id):
    workout = Workout.objects.get(id=workout_id,user=request.user)

    if request.method == 'POST':
        workout.name = request.POST.get('name')
        workout.date = request.POST.get('date')
        workout.duration = request.POST.get('duration')
        workout.workout_type = request.POST.get('workout_type')
        workout.difficulty = request.POST.get('difficulty')
        workout.notes = request.POST.get('notes')
        workout.completed = request.POST.get('completed')
        workout.save()
        return redirect('workout_detail',workout_id=workout.id)
    return render(request,'workout-templates/update.html',{'workout':workout})


def workout_delete(request,workout_id):
    workout = Workout.objects.get(id=workout_id, user=request.user)
    if request.method == 'POST':
        return redirect('workout_index')
    return render(request,'workout-templates/delete.html',{'workout':workout})




