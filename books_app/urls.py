from django.urls import path
from . import views

urlpatterns = [
    path('lab9/', views.lab9_menu),
    path('lab9/task1', views.lab9_task1),
    path('lab9/task2', views.publisher_tasks, {'task_num': '2'}),
    path('lab9/task3', views.publisher_tasks, {'task_num': '3'}),
    path('lab9/task4', views.publisher_tasks, {'task_num': '4'}),
    path('lab9/task5', views.publisher_tasks, {'task_num': '5'}),
    path('lab9/task6', views.publisher_tasks, {'task_num': '6'}),
]