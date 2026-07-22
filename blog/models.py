from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    publish_date = models.DateField(default=timezone.now)

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="articles"
    )

    class Meta:
        ordering = ["-publish_date"]

    def __str__(self):
        return self.title