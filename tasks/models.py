from django.db import models


class TaskManager(models.Manager):
    def create_task(self, title, description="", priority="medium", due_date=None, completed=False):
        return self.create(
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
            completed=completed,
        )

    def get_task(self, task_id):
        return self.filter(pk=task_id).first()

    def update_task(self, task_id, **changes):
        task = self.filter(pk=task_id).first()
        if task is None:
            return None

        for field, value in changes.items():
            setattr(task, field, value)
        task.save()
        return task

    def delete_task(self, task_id):
        task = self.filter(pk=task_id).first()
        if task is None:
            return False

        task.delete()
        return True


class Task(models.Model):
    PRIORITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    priority = models.CharField(
        max_length=6,
        choices=PRIORITY_CHOICES,
        default="medium",
    )
    due_date = models.DateField(
        null=True,
        blank=True,
        help_text="Select the task deadline",
    )
    completed = models.BooleanField(default=False)

    objects = TaskManager()

    def __str__(self):
        return self.title