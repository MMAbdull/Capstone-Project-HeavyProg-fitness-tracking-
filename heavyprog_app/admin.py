from django.contrib import admin
from .models import Workout, Exercise, WorkoutExercises

# Register your models here.


# class WorkoutAdmin(admin.ModelAdmin):
#     list_display = (
#         'user',
#         'name',
#         'date',
#         'duration',
#         'workout_type',
#         'difficulty',
#         'completed',
#         'created_at',
        
#         )
    
#     list_filter = ('workout_type', 'difficulty','completed','date')
#     search_fields = ('name','user__username')
#     ordering = ('-date',)

# #--------------------------------------------------------#

# class ExerciseAdmin(admin.ModelAdmin):
#     list_display = ('name','muscle_group','difficulty','created_at')
#     list_filter = ('muscle_group','difficulty')
#     search_fields = ('name','muscle_group')
#     ordering = ('name',)


# #--------------------------------------------------------#

# class WorkoutExerciseAdmin(admin.ModelAdmin):
#     list_display = (
#         'workout',
#         'exercise',
#         'sets',
#         'reps',
#         'weight',
#         'completed',
#         'created_at',
#         )
    
#     list_filter = ('completed','workout__date')
#     search_fields =  ('workout__name','exercise__name')
#     ordering = ('-created_at',)
    

