from django.db import models
from django.conf import settings

class Task(models.Model):
    user_id = models.IntegerField()
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title