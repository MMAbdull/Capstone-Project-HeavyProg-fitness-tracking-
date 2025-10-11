from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'heacyprog_app'

urlpatterns = [


#WORKOUTS
path('',views.workout_list,name = 'workout_list'),
path('workout/<int:pk>/',views.workout_detail,name = 'workout_detail'),
path('workout/add/',views.add_workout,name = 'add_workout'),
path('workout/<int:pk>/update/',views.workout_update,name = 'update_workout'),
path('workout/<int:pk>/delete/',views.workout_delete,name = 'delete_workout'),


#Auth
path('login/', auth_views.LoginView.as_view(), name='login'),
path('logout/', auth_views.LogoutView.as_view(next_page='heavyprog_app:login'), name='logout'),

]
