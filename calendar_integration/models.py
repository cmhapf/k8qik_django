from django.db import models

class Event(models.Model):
  groupid = models.IntegerField(blank=True, null=True)
  allDay = models.BooleanField(default=False)
  start = models.DateTimeField()
  end = models.DateTimeField()
  title = models.CharField(max_length=200)

  class Meta:
    verbose_name_plural = "Calendar Events"

def __str__(self):
  return self.title
