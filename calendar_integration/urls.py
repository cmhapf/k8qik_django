from django.urls import path
from .views import calendar, add_event, update, remove, all_events, calendar_home

app_name= "calendar_integration"

urlpatterns = [
    path('calendar_home', calendar_home, name="calendar_home"),
    path('calendar/', calendar, name="calendar"),
    path('add_event/', add_event, name="add_event"),
    path('update/', update, name="update"),
    path('remove/', remove, name="remove"),
    path('all_events/', all_events, name="all_events"),
]
