from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='Homepage'),

    #WORKOUT URLS

    path('workout-templates/',views.workout_index,name='workout-index'),
    path('workout-templates/<int:workout_id>/' , views.workout_detail,name='workout-detail'),
    path('workout-tamplates/create/',views.workout_create,name='workout-create'),
    path('workout-tamplates/<int:workout_id>/update/',views.workout_update,name='workout-update'),
    path('workout-templates/<int:workout_id>/delete/',views.workout_delete,name='workout-delete'),



]
