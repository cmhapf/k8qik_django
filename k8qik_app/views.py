from swap_app.models import SwapMeet
from .models import (
    Member,
    SilentKeys,
    Links,
    RagChewer,
    Equipment,
    RecentEvent,
    EventImages,
    TechQuestions,
    GeneralQuestions,
    ExtraQuestions,
    Event,
)
from django.contrib.auth.models import User
from .forms import (
    MemberForm,
    UserForm,
    LoadRagChewerForm,
    EventLoadForm,
    EventPhotosForm,
    LoadMembershipForm,
    LoadQuestionForm,
)
import os
import csv
import datetime
from random import choice
from django.shortcuts import render, redirect, HttpResponse
from django.views.generic.list import ListView
from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import JsonResponse

import pytz
from pathlib import Path
# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Import forms

# Import Models


User = get_user_model()


def home(request):
    recent_events = RecentEvent.objects.all()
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
        randomgeneral = ""
    extraquestions = ExtraQuestions.objects.all().order_by('?')[:1]
    if extraquestions:
        randomextra = choice(extraquestions)
    else:
        randomextra = ""
    dt = str(datetime.datetime.now())
    comingevents = Event.objects.filter(start__gte=dt).order_by('start')[:5]

    return render(request, 'k8qik_app/home.html', {"recent_events": recent_events, 'swapitems': swapitems, 'randomtech': randomtech, 'randomgeneral': randomgeneral, 'randomextra': randomextra, "comingevents": comingevents})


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
    return render(request, "k8qik_app/silent_key_detail.html", {"silentkeys": silentkeys})


class RagChewerList(ListView):
    model = RagChewer
    ordering = '-date'
    paginate_by = 25


def ragchewer_detail(request, id):
    ragchewer = RagChewer.objects.get(pk=id)
    return render(request, 'k8qik_app/ragchewer_detail.html', {'ragchewer': ragchewer})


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
                    messages.error(request, "There is already a record on file for " +
                                   str(datein.data) + ".  Please try again")
                    return render(request, 'k8qik_app/load_ragchewer.html')
                else:
                    ragchewer = RagChewer()
                    ragchewer.date = datein.data
                    ragchewer.rag_file_name = form.cleaned_data["rag_file_name"]
                    ragchewer.save()
                    messages.success(request, "Ragchewer for " +
                                     str(datein.data) + ' stored.')
                    return render(request, "k8qik_app/home.html")
            else:
                messages.error(request, 'Could not find the file to upload')
                return render(request, "k8qik_app/load_ragchewer.html")
        else:
            messages.error(request, 'Form did not validate')
            return render(request, "k8qik_app/load_ragchewer.html", {'form': form})
    #      else:
#            messages.error(request, "You are not authorized to upload Rag Chewers")
#            return render(request, "k8qik_app/home.html")
    else:
        form = LoadRagChewerForm()
        return render(request, 'k8qik_app/load_ragchewer.html', {'form': form})

######################################
# Radio Operations Menu
######################################


def repeaters(request):
    return render(request, "k8qik_app/radio_ops/repeaters.html")


def equipment(request):
    photos = Equipment.objects.all()
    return render(request, "k8qik_app/radio_ops/equipment.html", {'photos': photos})


def rep147(request):
    return render(request, "k8qik_app/radio_ops/rep147.html")


def rep146(request):
    return render(request, "k8qik_app/radio_ops/rep146.html")


def rep443(request):
    return render(request, "k8qik_app/radio_ops/rep443.html")


def aprs(request):
    return render(request, "k8qik_app/radio_ops/aprs.html")


def frequencies(request):
    return render(request, "k8qik_app/radio_ops/frequencies.html")


def nets(request):
    return render(request, "k8qik_app/radio_ops/nets.html")


def echolink(request):
    return render(request, "k8qik_app/radio_ops/echolink.html")


def radio_operations(request):
    return render(request, "k8qik_app/radio_ops/radio_operations.html")


def packet_freq(request):
    return render(request, "k8qik_app/radio_ops/packet_freq.html")


def packet_software(request):
    return render(request, "k8qik_app/radio_ops/packet_software.html")


def wiresx(request):
    return render(request, "k8qik_app/radio_ops/wiresx.html")


######################################
# Get Your License
######################################

def exam_sessions(request):
    return render(request, "k8qik_app/get_license/exam_sessions.html")


def training(request):
    return render(request, "k8qik_app/get_license/training.html")

######################################
# Amatuer Radio Links
######################################


def radio_links(request):
    links = Links.objects.all()
    return render(request, "k8qik_app/radio_links.html", {'links': links})

######################################
# Swap Meet
######################################


def swap_meet(request):
    swap = SwapMeet.objects.all()

    return render(request, "swap_app/index.html", {'swap': swap})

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
        return render(request, 'k8qik_app/update_profile.html', {'user_form': user_form, 'member_form': member_form})


class MemberList(ListView):
    model = Member
    paginate_by = 25
    ordering = 'user_id'


def member_view(request, id):
    member = Member.objects.get(pk=id)
    return render(request, 'k8qik_app/member_view.html', {'member': member})


def net_scripts(request):
    return render(request, 'k8qik_app/net_scripts.html')


def roster_search(request):
    if request.method == 'POST':
        search = request.POST['search']
        user = User.objects.filter(username=search.upper()).first()
        if user:
            member = user.member
            return render(request, 'k8qik_app/member_view.html', {'member': member})
        member_first = User.objects.filter(first_name__contains=search)
        member_last = User.objects.filter(last_name__contains=search)
        return render(request, "k8qik_app/roster_search.html", {'member_first': member_first, 'member_last': member_last})
    else:
        return render(request, "k8qik_app/roster_search.html", {})


######################################
# Administration Menu
######################################
@login_required
@transaction.atomic
def member_add(request):
    """ Add member """
    if User.is_staff:
        return redirect('/admin/auth/user/add/')
    else:
        messages.error(
            request, "You are not authorized to add members to the database.")
        return redirect('home')

######################################
# Contact Us
######################################


def contact_us(request):
    mem = Member.objects.all()
    return render(request, 'k8qik_app/contact_us.html', {'mem': mem})

######################################
# Recent  Events
######################################


@login_required
def event_load(request):
    if request.method == 'POST':
        eventform = EventLoadForm(request.POST)
        imageform = EventPhotosForm(request.POST, request.FILES)
        if eventform.is_valid():
            newevent = RecentEvent.objects.create(
                name=eventform.cleaned_data['name'],
                event_date=eventform.cleaned_data['event_date'],
                description=eventform.cleaned_data['description'],
            )
            eventpk = newevent.pk

            for uploaded_file in request.FILES.getlist('files'):
                eventimage = EventImages()
                eventimage.event = newevent
                eventimage.photo = uploaded_file
                eventimage.save()
            messages.success(
                request, "Your event and photos have been stored.")
            return render(request, 'k8qik_app/event_load.html')
        else:
            messages.error(
                request, "The form did not validate, please try again.")
            return render(request, 'k8qik_app/event_load.html', {'eventform': eventform, 'imageform': imageform})
    else:
        eventform = EventLoadForm()
        imageform = EventPhotosForm()
        return render(request, 'k8qik_app/event_load.html', {'eventform': eventform, 'imageform': imageform})

    return render(request, 'k8qik_app/event_load.html', {})


def event_list(request):
    events = RecentEvent.objects.all()
    return render(request, 'k8qik_app/home.html', {"events": events})


def event_detail(request, id):
    recent_event = RecentEvent.objects.get(pk=id)
    photos = EventImages.objects.filter(event=recent_event.pk)
    return render(request, 'k8qik_app/event_detail.html', {'recent_event': recent_event, 'photos': photos})


################################################
# Load Membership
# E
@login_required
@transaction.atomic
def membership_load(request):
    "Route to loading ExamTools Session file"
    if request.method == 'POST':
        form = LoadMembershipForm(request.POST, request.FILES)
        if form.is_valid():
            f = request.FILES["file"]
            filename = f.name
            if filename.endswith('.csv'):
                file = f.read().decode('utf-8').splitlines()
                reader = csv.DictReader(file)
                # Create a user and member record for each row in the file
                for row in reader:
                    user = User.objects.filter(username=row['Call'])
                    if user:
                        messages.error(request, str(
                            row['Call']) + ' already on file.')
                    else:
                        if row['Share'] == 'Y':
                            user = User.objects.create(
                                username=row['Call'],
                                password=("K8QIK" + str(row['Call'])),
                            )
                            user.first_name = row['First']
                            user.last_name = row['Last']
                            user.email = row['E-mail address']
                            user.active = True
                            user.save()

                            member = Member.objects.create(
                                user_id=user.pk,
                                address1=row['Address'],

                                city=row['City, State, Zip'],
                                state=row['State'],
                                zip_code=row['Zip'],
                                home_phone=row['Hm. Phone'],
                                cell_phone=row['Cell Phone'],
                                position='',
                                ve=False
                            )
                            messages.success(
                                request, 'Record created for ' + str(row['Call']))
                return render(request, 'k8qik_app/home.html', {})
            else:
                messages.error(request, "File is not a csv")
                return render(request, "k8qik_app/membership_load.html", {"form": form})
    else:
        form = LoadMembershipForm()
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
            filename = f.name
            if filename.endswith('.csv'):
                file = f.read().decode('utf-8').splitlines()
                reader = csv.DictReader(file)
                fc = request.POST['license_class']

                if fc == 'Technician':
                    for row in reader:
                        techquestion = TechQuestions.objects.create(
                            quesion_id=row['id'],
                            correct=row['correct'],
                            question=row['question'],
                            a=row['a'],
                            b=row['b'],
                            c=row['c'],
                            d=row['d'],
                            refs=row['refs'],
                        )
                    messages.success(
                        request,  "Technician questions stored successfully.")
                if fc == 'General':
                    for row in reader:
                        genealquestion = GeneralQuestions.objects.create(
                            quesion_id=row['id'],
                            correct=row['correct'],
                            question=row['question'],
                            a=row['a'],
                            b=row['b'],
                            c=row['c'],
                            d=row['d'],
                            refs=row['refs'],
                        )
                    messages.success(
                        request,  "General questions stored successfully.")
                if fc == 'Extra':
                    for row in reader:
                        extraquestion = ExtraQuestions.objects.create(
                            quesion_id=row['id'],
                            correct=row['correct'],
                            question=row['question'],
                            a=row['a'],
                            b=row['b'],
                            c=row['c'],
                            d=row['d'],
                            refs=row['refs'],
                        )
                    messages.success(
                        request,  "Extra  questions stored successfully.")
                return render(request, 'k8qik_app/home.html', {})
            else:
                messages.error(request, "File is not a json")
                return render(request, "k8qik_app/question_load.html", {"form": form})
    else:
        form = LoadQuestionForm()
    return render(request, "k8qik_app/question_load.html", {"form": form})

#############################################
#  K8QIK Calendar                           #
#############################################


def staff_home(request):
    return render(request, "k8qik_calendar/staff_home.html")


def member_home(request):
    return render(request, "k8qik_calendar/member_home.html")


def calendar(request):
    all_events = Event.objects.all()
    context = {
        "events": all_events,
    }
    return render(request, 'k8qik_calendar/calendar.html', context)


def all_events(request):
    all_events = Event.objects.all()
    out = []
    for event in all_events:
        out.append({
            'title': event.title,
            'id': event.id,
            'start': event.start.strftime("%m/%d/%Y, %H:%M:%S"),
            'end': event.end.strftime("%m/%d/%Y, %H:%M:%S"),
        })

    return JsonResponse(out, safe=False)


def add_event(request):
    start = request.GET.get("start", None)
    end = request.GET.get("end", None)
    title = request.GET.get("title", None)
    event = Event(title=str(title), start=start, end=end)
    event.save()
    data = {}
    return JsonResponse(data)


def update(request):
    start = request.GET.get("start", None)
    end = request.GET.get("end", None)
    title = request.GET.get("title", None)
    id = request.GET.get("id", None)
    event = Event.objects.get(id=id)
    event.start = start
    event.end = end
    event.title = title
    event.save()
    data = {}
    return JsonResponse(data)


def remove(request):
    id = request.GET.get("id", None)
    event = Event.objects.get(id=id)
    event.delete()
    data = {}
    return JsonResponse(data)
