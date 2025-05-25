from django.urls import path
from . import views



urlpatterns = [
    path('staff_home/', views.staff_home, name="staff_home"),
    path('member_home/', views.member_home, name="member_home"),
    path('calendar/', views.calendar, name="calendar"),
    path('add_event/', views.add_event, name="add_event"),
    path('update/', views.update, name="update"),
    path('remove/', views.remove, name="remove"),
    path('calendar_integration/all_events/', views.all_events, name="all_events"),
]
