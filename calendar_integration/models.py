from django.db import models

class Event(models.Model):
  title = models.CharField(max_length=200)
  start = models.DateTimeField()
  end = models.DateTimeField()




  class Meta:
    verbose_name_plural = "Calendar Events"

def __str__(self):
  return self.title
