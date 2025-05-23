import os.path
import pytz

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from allauth.socialaccount.models import SocialAccount,SocialToken

from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from oauth2_provider.views.generic import ProtectedResourceView

from .forms import AddEventForm
import datetime


from pathlib import Path
# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/calendar"]


class CalendarView(ProtectedResourceView):
    @method_decorator(login_required)
    def get(self, request, *args, **kwargs):

      #Fetches the User of the request
      qs=SocialAccount.objects.filter(user=request.user)

      #Fetches the Acces token of the User
      token=SocialToken.objects.filter(account=qs[0]).values('token')

      #The scope of service like if we want readonly etc
      SCOPES = ['https://www.googleapis.com/auth/calendar']

      #Finally making a connection request
      creds = Credentials(token[0]['token'],SCOPES )
      service = build('calendar', 'v3', credentials=creds)

      calendar = service.calendars().get(calendarId='011moh59m2hrgf6cdia5m75hho@group.calendar.google.com').execute()

      print (calendar['summary'])

      return render(request, "This is your calendar view")


#################################################################################
@login_required
def fetch_events(request):


    #Fetches the User of the request
#    qs=SocialAccount.objects.filter(user=request.user)

    #Fetches the Acces token of the User
#    token=SocialToken.objects.filter(account=qs[0]).values('token')

    #The scope of service like if we want readonly etc
#    SCOPES = ['https://www.googleapis.com/auth/calendar.events']

    #Finally making a connection request
#    creds = Credentials(token[0]['token'],SCOPES )






    service = build('calendar', 'v3', credentials=creds)

    try:

        # Call the Calendar API
        now = datetime.datetime.now(tz=datetime.timezone.utc).isoformat()
#        print("Getting the upcoming 10 events")
        events_result = (
            service.events()
            .list(
                calendarId="011moh59m2hrgf6cdia5m75hho@group.calendar.google.com",
                timeMin=now,
                maxResults=10,
                singleEvents=True,
                orderBy="startTime",
            )
            .execute()
        )
#        print("after events_result")
        events = events_result.get("items", [])
        if not events:
            print("No upcoming events found.")
            return
        for event in events:
            start = event["start"].get("dateTime", event["start"].get("date"))

            print(start, event["summary"])
        return render(request, "calendar_integration/display_events.html", {'events':events})
    except Exception as e:
       return render(request, f"An error occurred: {e}")

def display_events(request):
    return render(request, "calendar_integration/display_events.html")

@login_required
def add_event(request):
  print("in calendar_intetration/add_event  ")
  if request.method == 'POST':
    form=AddEventForm(request.POST)
    if form.is_valid():
      #Fetches the User of the request
      qs=SocialAccount.objects.filter(user=request.user)

      #Fetches the Acces token of the User
      token=SocialToken.objects.filter(account=qs[0]).values('token')

      #The scope of service like if we want readonly etc
      SCOPES = ['https://www.googleapis.com/auth/calendar.events']

      #Finally making a connection request
      creds = Credentials(token[0]['token'],SCOPES )
      service = build('calendar', 'v3', credentials=creds)

      title = form.cleaned_data['event_title']
      startdate = form.cleaned_data['eventstart_datetime'].isoformat()
      enddate = form.cleaned_data['eventend_datetime'].isoformat()


      EVENT = {
        'summary': title,
        'start': {
           'dateTime': startdate,
           'timeZone': 'America/New_York'
        },
        'end': {
            'dateTime': enddate,
            'timeZone': 'America/Los_Angeles',
          },
      }
      e = service.events().insert(calendarId='011moh59m2hrgf6cdia5m75hho@group.calendar.google.com',
        body=EVENT).execute()


      messages.success(request, "Event added")
      return render(request, "k8qik_app/home.html")
  else:
    print('in get')
    form=AddEventForm()
    return render(request, "calendar_integration/add_event.html", {'form':form})
