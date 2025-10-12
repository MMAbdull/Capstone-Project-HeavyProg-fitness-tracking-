from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='homepage'),

    #WORKOUT URL'S

    path('workouts-templates/',views.workout_index,name='workout-index'),
    path('workouts-templates/<int:workout_id>/' , views.workout_detail,name='workout-detail'),
    path('workouts-templates/create/',views.workout_create,name='workout-create'),
    path('workouts-templates/<int:workout_id>/update/',views.workout_update,name='workout-update'),
    path('workouts-templates/<int:workout_id>/delete/',views.workout_delete,name='workout-delete'),


    #EXERCISE URL'S

    path('exercises-templates/',views.exercise_index,name='exercise-index'),
    path('exercises-templates/<int:exercise_id>/',views.exercise_detail,name='exercise-detail'),
    path('exercises-templates/create/',views.exercise_create,name='exercise-create'),
    path('exercises-templates/<int:exercise_id>/update',views.exercise_update,name='exercise-update'),
    path('exercises-templates/<int:exercise_id>/delete',views.exercise_delete,name='exercise-delete'),



]
