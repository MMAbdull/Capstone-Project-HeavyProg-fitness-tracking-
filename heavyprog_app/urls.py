from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='homepage'),

    #WORKOUT URLS

    path('workouts-templates/',views.workout_index,name='workout-index'),
    path('workouts-templates/<int:workout_id>/' , views.workout_detail,name='workout-detail'),
    path('workouts-templates/create/',views.workout_create,name='workout-create'),
    path('workouts-templates/<int:workout_id>/update/',views.workout_update,name='workout-update'),
    path('workouts-templates/<int:workout_id>/delete/',views.workout_delete,name='workout-delete'),



]
