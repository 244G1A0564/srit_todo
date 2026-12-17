from django.urls import path

from . import views


urlpatterns = [
    path("", views.task_board, name="task_board"),
    path("tasks/<int:task_id>/update/", views.update_task, name="update_task"),
    path("tasks/<int:task_id>/delete/", views.delete_task, name="delete_task"),
]
