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



    #WORKOUT-EXERCISE URL'S
    path('workout-exercises-templates/', views.workout_exercise_index, name='workout-exercise-index'),
    path('workout-exercises-templates/create/', views.workout_exercise_create, name='workout-exercise-create'),
    path('workout-exercises-templates/<int:id>/', views.workout_exercise_detail, name='workout-exercise-detail'),
    path('workout-exercises-templates/<int:id>/update/', views.workout_exercise_update, name='workout-exercise-update'),
    path('workout-exercises-templates/<int:id>/delete/', views.workout_exercise_delete, name='workout-exercise-delete'),


    # AUTHENTICATION 
    path('registration/signup/', views.signup_view, name='signup'),
    path('registration/login/', views.signin_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    

]
