from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import WorkoutForms
from .models import Workout , Exercise ,WorkoutExercises
from datetime import date



#------------------Home----------------#
def home(request):
    user_workouts = Workout.objects.filter(user=request.user)
    total_workouts = user_workouts.count()
    completed_workouts = user_workouts.filter(completed=True).count()
    pending_workouts = user_workouts.filter(completed=False).count()

    context = {
        'total_workouts': total_workouts,
        'completed_workouts': completed_workouts,
        'pending_workouts': pending_workouts,
    }
    return render(request, 'Homepage.html', context)

#--------------WORKOUT CRUD-----------#
@login_required
def workout_index(request):
    workouts = Workout.objects.filter(user=request.user)
    return render(request, 'workouts-templates/index.html', {'workouts': workouts})

@login_required
def workout_detail(request,workout_id):
    workout = Workout.objects.get(id=workout_id,user=request.user)
    return render(request,'workouts-templates/detail.html',{'workout':workout})

@login_required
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
            user=request.user,
            name=name,
            date=date_input,
            duration=duration,
            workout_type=workout_type,
            difficulty=difficulty,
            notes=notes,
            completed=completed
        )
        return redirect('workout-index')
    
    context = {
        'today': date.today().isoformat(),
        'WORKOUT_TYPES': Workout.WORKOUT_TYPES,
        'DIFFICULTY_CHOICES': Workout.DIFFICULTY_CHOICES,
    }
    return render(request, 'workouts-templates/create.html', context)


@login_required
def workout_update(request, workout_id):
    workout = Workout.objects.get(id=workout_id, user=request.user)

    if request.method == 'POST':
        workout.name = request.POST.get('name')
        workout.date = request.POST.get('date')
        workout.duration = request.POST.get('duration')
        workout.workout_type = request.POST.get('workout_type')
        workout.difficulty = request.POST.get('difficulty')
        workout.notes = request.POST.get('notes')
        workout.completed = request.POST.get('completed') == 'on'
        workout.save()
        return redirect('workout-detail', workout_id=workout.id)

    context = {
        'workout': workout,
        'WORKOUT_TYPES': Workout.WORKOUT_TYPES,      
        'DIFFICULTY_CHOICES': Workout.DIFFICULTY_CHOICES,  
    }
    return render(request, 'workouts-templates/update.html', context)
@login_required
def workout_delete(request,workout_id):
    workout = Workout.objects.get(id=workout_id, user=request.user)
    if request.method == 'POST':
        workout.delete()
        return redirect('workout-index')
    return render(request,'workouts-templates/delete.html',{'workout':workout})




#--------------Exercise CRUD-----------#
@login_required
def exercise_index(request):
    exercises = Exercise.objects.all()
    return render(request,'exercises-templates/index.html',{'exercises':exercises})

@login_required
def exercise_detail(request,exercise_id):
    exercise = Exercise.objects.get(id=exercise_id)
    return render(request,'exercises-templates/detail.html',{'exercise' : exercise})

def exercise_create(request):
    MUSCLE_GROUP = Exercise.MUSCLE_GROUP
    DIFFICULTY_CHOICES = Exercise.DIFFICULTY_CHOICES

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        muscle_group = request.POST.get('muscle_group')
        difficulty = request.POST.get('difficulty')

        Exercise.objects.create(
            name=name,
            description=description,
            muscle_group=muscle_group,
            difficulty=difficulty,
            created_at=date.today()
        )

        return redirect('exercise-index')

    context = {
        'MUSCLE_GROUP': MUSCLE_GROUP,
        'DIFFICULTY_CHOICES': DIFFICULTY_CHOICES,
    }
    return render(request, 'exercises-templates/create.html', context)

@login_required
def exercise_update(request,exercise_id):
    exercise = Exercise.objects.get(id=exercise_id)
    MUSCLE_GROUP = Exercise.MUSCLE_GROUP
    DIFFICULTY_CHOICES = Exercise.DIFFICULTY_CHOICES

    if request.method == 'POST':
        exercise.name = request.POST.get('name')
        exercise.description = request.POST.get('description')
        exercise.muscle_group = request.POST.get('muscle_group')
        exercise.difficulty = request.POST.get('difficulty')

        exercise.save()

        return redirect('exercise-detail',exercise_id = exercise.id)
    context = {
        'exercise': exercise,
        'MUSCLE_GROUP': MUSCLE_GROUP,
        'DIFFICULTY_CHOICES': DIFFICULTY_CHOICES,
    }
    return render(request,'exercises-templates/update.html', context)

@login_required
def exercise_delete(request,exercise_id):
    exercise = Exercise.objects.get(id=exercise_id)

    if request.method == 'POST':
        exercise.delete()
        return redirect('exercise-index')
    return render(request,'exercises-templates/delete.html',{'exercise' : exercise})

#--------------WORKOUT-EXERCISES CRUD-----------#
@login_required
def workout_exercise_index(request):
    workout_exercises = WorkoutExercises.objects.filter(workout__user=request.user)
    return render(request, 'workout-exercise-templates/index.html', {'workout_exercises': workout_exercises})
@login_required
def workout_exercise_detail(request, id):
    workout_exercise = WorkoutExercises.objects.get(id=id)
    return render(request, 'workout-exercise-templates/detail.html', {'workout_exercise': workout_exercise})
@login_required
def workout_exercise_create(request):
    if request.method == 'POST':
        workout_id = request.POST.get('workout')
        exercise_id = request.POST.get('exercise')
        sets = request.POST.get('sets')
        reps = request.POST.get('reps')
        weight = request.POST.get('weight')
        notes = request.POST.get('notes')
        order = request.POST.get('order', 1)

        workout = Workout.objects.get(id=workout_id, user=request.user)  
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
    
    workouts = Workout.objects.filter(user=request.user)  
    exercises = Exercise.objects.all()
    return render(request, 'workout-exercise-templates/workout_exercise_form.html', {'workouts': workouts, 'exercises': exercises})

@login_required
def workout_exercise_update(request, id):
    workout_exercise = WorkoutExercises.objects.get(id=id)

    if request.method == 'POST':
        workout_id = request.POST.get('workout')
        workout_exercise.workout = Workout.objects.get(id=workout_id, user=request.user)
        workout_exercise.exercise_id = request.POST.get('exercise')
        workout_exercise.sets = request.POST.get('sets')
        workout_exercise.reps = request.POST.get('reps')
        workout_exercise.weight = request.POST.get('weight')
        workout_exercise.notes = request.POST.get('notes')
        workout_exercise.order = request.POST.get('order', 1)
        workout_exercise.completed = 'completed' in request.POST
        workout_exercise.save()
        return redirect('workout-exercise-detail', id=workout_exercise.id)

    workouts = Workout.objects.filter(user=request.user)  
    exercises = Exercise.objects.all()
    return render(request, 'workout-exercise-templates/workout_exercise_form.html', {'workout_exercise': workout_exercise, 'workouts': workouts, 'exercises': exercises})

@login_required
def workout_exercise_delete(request, id):
    workout_exercise = WorkoutExercises.objects.get(id=id)
    if request.method == 'POST':
        workout_exercise.delete()
        return redirect('workout_exercise_list')
    return render(request, 'workout-exercise-templates/delete.html', {'workout_exercise': workout_exercise})


#--------------AUTH-----------#
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, "Passwords do not match")
            return render(request, 'registration/signup.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return render(request, 'registration/signup.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return render(request, 'registration/signup.html')

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'registration/signup.html')


def signin_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('homepage')
        else:
            messages.error(request, "Invalid username or password")
            return render(request, 'registration/login.html')

    return render(request, 'registration/login.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')