from django import forms
from django.utils.timezone import make_aware
from datetime import datetime
from django.forms import DateTimeField





class AddEventForm(forms.Form):
  event_title = forms.CharField(max_length=50)
  eventstart_datetime = forms.SplitDateTimeField(
        widget=forms.SplitDateTimeWidget(
            date_attrs={'type': 'date', 'class': 'date-input'},
            time_attrs={'type': 'time', 'class': 'time-input'}
        ),
        label="Start Date and Time"
  )
  eventend_datetime = forms.SplitDateTimeField(
        widget=forms.SplitDateTimeWidget(
            date_attrs={'type': 'date', 'class': 'date-input'},
            time_attrs={'type': 'time', 'class': 'time-input'}
        ),
        label="End Date and Time"
  )
