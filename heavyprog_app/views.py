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




#--------------Exercise CRUD-----------#

def exercise_index(request):
    exercise = Exercise.objects.all()
    return render(request,'exercises-templates/index.html',{'exercise':exercise})


def exercise_detail(request,exercise_id):
    exercise = Exercise.objects.get(id=exercise_id)
    return render(request,'exercises-templates/detail.html',{'exercise' : exercise})


def exercise_create(request):
    if request.method =='POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        muscle_group = request.POST.get('muscle_group')
        difficulty = request.POST.get('difficulty')
        
        Exercise.objects.create(
            name = name,
            description = description,
            muscle_group = muscle_group,
            difficulty = difficulty,
            created_at=date.today()
        )

        return redirect('exercise-index')
    return render(request,'exercises-templates/create.html')


def exercise_update(request,exercise_id):
    exercise = Exercise.objects.get(id=exercise_id)

    if request.method == 'POST':
        exercise.name = request.POST.get('name')
        exercise.description = request.POST.get('description')
        exercise.muscle_group = request.POST.get('muscle_group')
        exercise.difficulty = request.POST.get('difficulty')

        exercise.save()

        return redirect('exercise-detail',exercise_id = exercise.id)
    return render(request,'exercises-templates/update.html', {'exercise' : exercise})


def exercise_delete(request,exercise_id):
    exercise = Exercise.objects.get(id=exercise_id)

    if request.method == 'POST':
        exercise.delete()
        return redirect('exercise-index')
    return render(request,'exercises-templates/delete.html',{'exercise' : exercise})

#--------------WORKOUT-Exercise CRUD-----------#

def workout_exercise_index(request):
    workout_exercises = WorkoutExercises.objects.all()
    return render(request, 'workout-exercises-templates/index.html', {'workout_exercises': workout_exercises})

def workout_exercise_detail(request, id):
    workout_exercise = WorkoutExercises.objects.get(id=id)
    return render(request, 'workout-exercises-templates/detail.html', {'workout_exercise': workout_exercise})

def workout_exercise_create(request):
    if request.method == 'POST':
        workout_id = request.POST.get('workout')
        exercise_id = request.POST.get('exercise')
        sets = request.POST.get('sets')
        reps = request.POST.get('reps')
        weight = request.POST.get('weight')
        notes = request.POST.get('notes')
        order = request.POST.get('order', 1)

        workout = Workout.objects.get(id=workout_id)
        exercise = Exercise.objects.get(id=exercise_id)

        WorkoutExercises.objects.create(
            workout=workout,
            exercise=exercise,
            sets=sets,
            reps=reps,
            weight=weight,
            notes=notes,
            order=order
        )
        return redirect('workout-exercise-index')
    
    workouts = Workout.objects.all()
    exercises = Exercise.objects.all()
    return render(request, 'workout-exercises-templates/workout_exercise_form.html', {'workouts': workouts, 'exercises': exercises})

def workout_exercise_update(request, id):
    workout_exercise = WorkoutExercises.objects.get(id=id)

    if request.method == 'POST':
        workout_exercise.workout_id = request.POST.get('workout')
        workout_exercise.exercise_id = request.POST.get('exercise')
        workout_exercise.sets = request.POST.get('sets')
        workout_exercise.reps = request.POST.get('reps')
        workout_exercise.weight = request.POST.get('weight')
        workout_exercise.notes = request.POST.get('notes')
        workout_exercise.order = request.POST.get('order', 1)
        workout_exercise.completed = 'completed' in request.POST
        workout_exercise.save()
        return redirect('workout-exercise-detail', id=workout_exercise.id)

    workouts = Workout.objects.all()
    exercises = Exercise.objects.all()
    return render(request, 'workout-exercises-templates/workout_exercise_form.html', {'workout_exercise': workout_exercise, 'workouts': workouts, 'exercises': exercises})

def workout_exercise_delete(request, id):
    workout_exercise = WorkoutExercises.objects.get(id=id)
    if request.method == 'POST':
        workout_exercise.delete()
        return redirect('workout_exercise_list')
    return render(request, 'workout-exercises-templates/delete.html', {'workout_exercise': workout_exercise})


