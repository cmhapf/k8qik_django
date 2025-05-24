from django.db import models

class Event(models.Model):
  summary = models.CharField(max_length=200)
  start_time = models.DateTimeField()
  end_time = models.DateTimeField()

  class Meta:
    verbose_name_plural = "Calendar Events"

def __str__(self):
  return self.title
