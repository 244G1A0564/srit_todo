from datetime import datetime

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Task


class TaskBoardTests(TestCase):
    def test_board_renders_and_creates_task_with_due_date(self):
        response = self.client.get(reverse("task_board"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "task_board.html")

        response = self.client.post(
            reverse("task_board"),
            {
                "title": "Plan the week",
                "description": "Review priorities",
                "due_date": "2026-12-20T17:00",
            },
        )

        self.assertRedirects(response, reverse("task_board"))
        task = Task.objects.get(title="Plan the week")
        self.assertEqual(task.description, "Review priorities")
        self.assertEqual(
            task.due_date,
            timezone.make_aware(datetime(2026, 12, 20, 17, 0)),
        )

        response = self.client.get(reverse("task_board"))
        self.assertContains(response, 'value="2026-12-20T17:00"')

    def test_task_can_be_updated_and_deleted(self):
        task = Task.objects.create(title="Draft notes")

        response = self.client.post(
            reverse("update_task", args=[task.pk]),
            {
                "title": "Review notes",
                "description": "Before the meeting",
                "completed": "on",
                "due_date": "",
            },
        )

        self.assertRedirects(response, reverse("task_board"))
        task.refresh_from_db()
        self.assertEqual(task.title, "Review notes")
        self.assertTrue(task.completed)

        response = self.client.post(reverse("delete_task", args=[task.pk]))

        self.assertRedirects(response, reverse("task_board"))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

    def test_delete_requires_post(self):
        task = Task.objects.create(title="Keep this task")

        response = self.client.get(reverse("delete_task", args=[task.pk]))

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Task.objects.filter(pk=task.pk).exists())
