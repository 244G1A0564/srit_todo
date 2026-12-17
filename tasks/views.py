from django.contrib import messages
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


def task_board(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Task added.")
            return redirect("task_board")
    else:
        form = TaskForm()

    tasks = Task.objects.order_by(
        "completed", F("due_date").asc(nulls_last=True), "id"
    )
    return render(
        request,
        "task_board.html",
        {
            "tasks": tasks,
            "create_form": form,
            "open_count": Task.objects.filter(completed=False).count(),
            "completed_count": Task.objects.filter(completed=True).count(),
        },
    )


@require_POST
def update_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    form = TaskForm(request.POST, instance=task)
    if form.is_valid():
        form.save()
        messages.success(request, "Task changes saved.")
    else:
        errors = "; ".join(
            f"{field}: {', '.join(error_list)}"
            for field, error_list in form.errors.items()
        )
        messages.error(request, f"Task was not updated. {errors}")
    return redirect("task_board")


@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.delete()
    messages.success(request, "Task deleted.")
    return redirect("task_board")
