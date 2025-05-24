from django.urls import path
from . import views

app_name= "calendar_integration"

urlpatterns = [
    path('', views.home, name="index"),
    path('calendar_integration/calendar/', views.calendar, name="calendar"),
    path('calendar_integration/add_event/', views.add_event, name="add_event"),
    path('calendar_integration/update/', views.update, name="update"),
    path('calendar_integration/remove/', views.remove, name="remove"),
    path('calendar_integration/all_events/', views.all_events, name="all_events"),
]
