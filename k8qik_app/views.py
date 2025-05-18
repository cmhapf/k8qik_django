import os
import csv
import datetime
from random import choice
from django.shortcuts import render, redirect, HttpResponse
from django.views.generic.list import ListView
from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model,login
from django.contrib.auth.decorators import login_required
from django.db import transaction

##############################
# Signin with Google
##############################
from django.views.decorators.csrf import csrf_exempt
from google.oauth2 import id_token
from google.auth.transport import requests

#############################
# Google Calenader
############################
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

import pytz
from pathlib import Path
# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Import forms
from .forms import (
    MemberForm,
    UserForm,
    LoadRagChewerForm,
    EventLoadForm,
    EventPhotosForm,
    LoadMembershipForm,
    LoadQuestionForm,
)

# Import Models
from django.contrib.auth.models import User
from .models import (
    Member,
    SilentKeys,
    Links,
    RagChewer,
    Equipment,
    Event,
    EventImages,
    TechQuestions,
    GeneralQuestions,
    ExtraQuestions,
)

from swap_app.models import SwapMeet

User = get_user_model()


def home(request):
  events = Event.objects.all()
  swapitems = SwapMeet.objects.all()
  techquestions = TechQuestions.objects.all().order_by('?')[:1]
  if techquestions:
    randomtech = choice(techquestions)
  else:
    randomtech = ""

  generalquestions = GeneralQuestions.objects.all().order_by('?')[:1]
  if generalquestions:
    randomgeneral = choice(generalquestions)
  else:
    randomgeneral =""
  extraquestions = ExtraQuestions.objects.all().order_by('?')[:1]
  if extraquestions:
    randomextra = choice(extraquestions)
  else:
    randomextra = ""
#  comingevents = fetch_events(request)  # uncomment this to fetch items from Google Calendar
  comingevents = ["summary:none"]
  return render(request, 'k8qik_app/home.html', {"events":events, 'swapitems':swapitems, 'randomtech':randomtech, 'randomgeneral':randomgeneral, 'randomextra':randomextra, "comingevents":comingevents})

def fetch_events(request):

    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
             )
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

########################################### test retrieval to print

#    try:
        service = build("calendar", "v3", credentials=creds)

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

        # Prints the start and name of the next 10 events
        for event in events:
            start = event["start"].get("dateTime", event["start"].get("date"))

            print(start, event["summary"])
    return (events)





######################################
# Club Info Menu
######################################
def docs(request):
    """ Documents Route"""
    return render(request, "k8qik_app/club_info/docs.html")

class SilentKeysList(ListView):
    model = SilentKeys
    ordering = "-passed_date"


def silent_key_detail(request, id):
    silentkeys = SilentKeys.objects.get(pk=id)
    return render(request, "k8qik_app/silent_key_detail.html", {"silentkeys":silentkeys})

class RagChewerList(ListView):
    model = RagChewer
    ordering = '-date'
    paginate_by = 25

def ragchewer_detail(request, id):
    ragchewer = RagChewer.objects.get(pk=id)
    return render(request, 'k8qik_app/ragchewer_detail.html', {'ragchewer':ragchewer})


@login_required
def load_ragchewer(request):
    if request.method == 'POST':
        form = LoadRagChewerForm(request.POST, request.FILES)
        datein = form['date']

        if request.user.is_staff:
            if form.is_valid():


 #               if filename.endswith('.pdf'):
                ragchewer = RagChewer.objects.filter(date=datein.data)
                if ragchewer:
                    messages.error(request, "There is already a record on file for " + str(datein.data) + ".  Please try again")
                    return render(request, 'k8qik_app/load_ragchewer.html')
                else:
                    ragchewer=RagChewer()
                    ragchewer.date = datein.data
                    ragchewer.rag_file_name=form.cleaned_data["rag_file_name"]
                    ragchewer.save()
                    messages.success(request, "Ragchewer for "+str(datein.data) + ' stored.')
                    return render(request, "k8qik_app/home.html")
            else:
                messages.error(request, 'Could not find the file to upload' )
                return render(request, "k8qik_app/load_ragchewer.html")
        else:
                messages.error(request, 'Form did not validate' )
                return render(request, "k8qik_app/load_ragchewer.html", {'form':form})
  #      else:
#            messages.error(request, "You are not authorized to upload Rag Chewers")
#            return render(request, "k8qik_app/home.html")
    else:
        form = LoadRagChewerForm()
        return render(request, 'k8qik_app/load_ragchewer.html', {'form':form})

######################################
# Radio Operations Menu
######################################
def repeaters(request):
    return render(request, "k8qik_app/radio_ops/repeaters.html")

def equipment(request):
    photos= Equipment.objects.all()
    return render(request, "k8qik_app/radio_ops/equipment.html", {'photos':photos})

def rep147(request):
    return render(request, "k8qik_app/radio_ops/rep147.html")

def rep146(request):
    return render(request,"k8qik_app/radio_ops/rep146.html")

def rep443(request):
    return render(request,"k8qik_app/radio_ops/rep443.html")

def aprs(request):
    return render(request,"k8qik_app/radio_ops/aprs.html")

def frequencies(request):
    return render(request,"k8qik_app/radio_ops/frequencies.html")

def nets(request):
    return render(request,"k8qik_app/radio_ops/nets.html")

def echolink(request):
    return render(request,"k8qik_app/radio_ops/echolink.html")

def radio_operations(request):
    return render(request,"k8qik_app/radio_ops/radio_operations.html")

def packet_freq(request):
    return render(request,"k8qik_app/radio_ops/packet_freq.html")

def packet_software(request):
    return render(request,"k8qik_app/radio_ops/packet_software.html")

def wiresx(request):
    return render(request,"k8qik_app/radio_ops/wiresx.html")




######################################
# Get Your License
######################################

def exam_sessions(request):
    return render(request,"k8qik_app/get_license/exam_sessions.html")

def training(request):
    return render(request,"k8qik_app/get_license/training.html")

######################################
# Amatuer Radio Links
######################################

def radio_links(request):
    links = Links.objects.all()
    return render(request, "k8qik_app/radio_links.html", {'links':links})

######################################
# Swap Meet
######################################

def swap_meet(request):
    swap = SwapMeet.objects.all()

    return render(request, "swap_app/index.html", {'swap':swap})

######################################
# Member Menu
######################################

@login_required
@transaction.atomic
def update_profile(request):
    if request.method == "POST":
        user_form = UserForm(request.POST, instance=request.user)
        member_form = MemberForm(request.POST, instance=request.user.member)
        if user_form.is_valid() and member_form.is_valid():
            user_form.save()
            member_form.save()
            messages.success(request, "Member profile successfully updated")
            return render(request, 'k8qik_app/home.html')
        else:
            messages.error(request, "The data on the form did not validate.")
            return render(request, 'k8qik_app/home.html')
    else:
        user_form = UserForm(instance=request.user)
        member_form = MemberForm(instance=request.user.member)
        return render(request, 'k8qik_app/update_profile.html', {'user_form':user_form, 'member_form':member_form})

class MemberList(ListView):
    model = Member
    paginate_by = 25
    ordering = 'user_id'


def member_view(request, id):
    member = Member.objects.get(pk=id)
    return render(request, 'k8qik_app/member_view.html', {'member':member})

def net_scripts(request):
    return render(request, 'k8qik_app/net_scripts.html')


######################################
# Administration Menu
######################################
@login_required
@transaction.atomic
def member_add(request):
    """ Add member """
    if User.is_staff:
        return redirect( '/admin/auth/user/add/')
    else:
        messages.error(request, "You are not authorized to add members to the database.")
        return redirect('home')

######################################
# Contact Us
######################################
def contact_us(request):
    mem = Member.objects.all()
    return render(request, 'k8qik_app/contact_us.html', {'mem':mem})

######################################
# Events
######################################


@login_required
def event_load(request):
    if request.method == 'POST':
        eventform = EventLoadForm(request.POST)
        imageform = EventPhotosForm(request.POST, request.FILES)
        if eventform.is_valid():
            newevent = Event.objects.create(
            name = eventform.cleaned_data['name'],
            event_date =eventform.cleaned_data['event_date'],
            description=eventform.cleaned_data['description'],
            )
            eventpk = newevent.pk

            for uploaded_file in request.FILES.getlist('files'):
                eventimage = EventImages()
                eventimage.event=newevent
                eventimage.photo=uploaded_file
                eventimage.save()
            messages.success(request, "Your event and photos have been stored.")
            return render(request, 'k8qik_app/event_load.html')
        else:
            messages.error(request, "The form did not validate, please try again.")
            return render(request, 'k8qik_app/event_load.html', {'eventform':eventform, 'imageform':imageform})
    else:
        eventform = EventLoadForm()
        imageform = EventPhotosForm()
        return render(request, 'k8qik_app/event_load.html', {'eventform':eventform, 'imageform':imageform})


    return render(request, 'k8qik_app/event_load.html', {})

def event_list(request):
    events = Event.objects.all()
    return render(request, 'k8qik_app/home.html', {"events":events})

def event_detail(request, id):
    event = Event.objects.get(pk=id)
    photos = EventImages.objects.filter(event=event.pk)
    return render(request, 'k8qik_app/event_detail.html', {'event':event, 'photos':photos})


################################################
# Load Membership
###############################################E
@login_required
@transaction.atomic
def membership_load(request):
    "Route to loading ExamTools Session file"
    if request.method == 'POST':
        form = LoadMembershipForm(request.POST, request.FILES)
        if form.is_valid():
            f = request.FILES["file"]
            filename= f.name
            if filename.endswith('.csv'):
                file = f.read().decode('utf-8').splitlines()
                reader = csv.DictReader(file)
                # Create a user and member record for each row in the file
                for row in reader:
                    user =User.objects.filter(username = row['Call'])
                    if user:
                        messages.error(request, str(row['Call']) + ' already on file.')
                    else:
                        if row['Share'] == 'Y':
                          user=User.objects.create(
                            username = row['Call'],
                            password = ("K8QIK" + str(row['Call'])),
                          )
                          user.first_name = row['First']
                          user.last_name = row['Last']
                          user.email = row['E-mail address']
                          user.active = True
                          user.save()

                          member=Member.objects.create(
                              user_id = user.pk,
                              address1 = row['Address'],

                              city = row['City, State, Zip'],
#                              state = row['State'],
#                              zip_code = row['Zip'],
                              home_phone = row['Hm. Phone'],
                              cell_phone = row['Cell Phone'],
                              position = '',
                              ve = False
                            )
                          messages.success(request, 'Record created for ' + str(row['Call']) )
                return render(request, 'k8qik_app/home.html' , {})
            else:
                messages.error(request, "File is not a csv")
                return render(request, "k8qik_app/membership_load.html", {"form": form})
    else:
        form=LoadMembershipForm()
    return render(request, "k8qik_app/membership_load.html", {"form": form})

###################################################
# Load Question Pools
###################################################
@login_required
@transaction.atomic
def question_load(request):
    "Route to loading ExamTools Session file"
    if request.method == 'POST':
        form = LoadQuestionForm(request.POST, request.FILES)
        if form.is_valid():
            f = request.FILES["file"]
            filename= f.name
            if filename.endswith('.csv'):
                file = f.read().decode('utf-8').splitlines()
                reader = csv.DictReader(file)
                fc =request.POST['license_class']

                print(fc)
                if fc == 'Technician':
                    for row in reader:
                        techquestion=TechQuestions.objects.create(
                            quesion_id = row['id'],
                            correct = row['correct'],
                            question= row['question'],
                            a = row['a'],
                            b = row['b'],
                            c = row['c'],
                            d = row['d'],
                            refs = row['refs'],
                        )
                    messages.success(request,  "Technician questions stored successfully.")
                if fc == 'General':
                    for row in reader:
                        genealquestion=GeneralQuestions.objects.create(
                            quesion_id = row['id'],
                            correct = row['correct'],
                            question= row['question'],
                            a = row['a'],
                            b = row['b'],
                            c = row['c'],
                            d = row['d'],
                            refs = row['refs'],
                        )
                    messages.success(request,  "General questions stored successfully.")
                if fc == 'Extra':
                    for row in reader:
                        extraquestion=ExtraQuestions.objects.create(
                            quesion_id = row['id'],
                            correct = row['correct'],
                            question= row['question'],
                            a = row['a'],
                            b = row['b'],
                            c = row['c'],
                            d = row['d'],
                            refs = row['refs'],
                        )
                    messages.success(request,  "Extra  questions stored successfully.")
                return render(request, 'k8qik_app/home.html' , {})
            else:
                messages.error(request, "File is not a json")
                return render(request, "k8qik_app/question_load.html", {"form": form})
    else:
        form=LoadQuestionForm()
    return render(request, "k8qik_app/question_load.html", {"form": form})
