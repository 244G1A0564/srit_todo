from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "due_date", "completed"]
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "What needs to get done?", "maxlength": 200}
            ),
            "description": forms.Textarea(
                attrs={"placeholder": "Add a few details...", "rows": 3}
            ),
            "due_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }
