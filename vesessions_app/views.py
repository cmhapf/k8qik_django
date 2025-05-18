
""" Set up views for pages """
from django.shortcuts import render, redirect
from django.views.generic.list import ListView
from django.views.generic.edit import UpdateView, CreateView, DeleteView
from django.views.generic.detail import DetailView

from django.urls import reverse_lazy
from django.db import transaction
import csv
import json
from django.contrib import messages

from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import  PasswordResetView


# Import models
from .models import Applicant, Exam, Session, ves

# Import forms
from .forms import  LoadVeCsvForm, LoadSessionForm, LoadApplicantForm, vesForm, VEStatsForm, SignUpForm
# Create your views here.

@login_required
def home(request):
    """ Home Url Render"""
    return render(request, "VESessions_app/home.html")

def k8qik(request):
    return render(request, "k8qik_app/home.html")

def success(request):
    """ Success  Url Render"""
    return render(request, "VESessions_app/success.html")

@login_required
def session_load(request):
    "Route to loading ExamTools Session file"
    if request.method == 'POST':
        form = LoadSessionForm(request.POST, request.FILES)
        if form.is_valid():
            f = request.FILES["file"]
            filename= f.name
            if filename.endswith('.json'):
                handle_session_file(request, request.FILES["file"])
            else:
                messages.error(request, "File is not a json")
                return render(request, "VESessions_app/session_load.html", {"form": form})
    else:
        form=LoadSessionForm()
    return render(request, "VESessions_app/session_load.html", {"form": form})


class SessionList(ListView):
    """ List Sessions """
    model = Session
    ordering = "dateTime"
    paginate_by = 20


class SessionUpdate(UpdateView):
    model =Session
    fields = '__all__'
    success_url = reverse_lazy('success')


class SessionDetail(DetailView):
    model =Session
    fields = '__all__'
    context_object_name = 'session'

@login_required
def session_retrieve(request, id):
    session=Session.objects.get(pk=id)
    applicants=session.applicant.all()
    return render(request, "VESessions_app/session_retrieve.html",{"session":session, "applicants":applicants})

@login_required
def session_search(request):
    if request.method == 'POST':
        searched = request.POST['searched']
        session = Session.objects.filter(dateTime__contains=searched).all()
        return render(request, 'VESessions_app/session_search.html', {'searched':searched, 'session':session})
    else:
        return render(request, 'VESessions_app/session_search.html', {})

@login_required
@transaction.atomic
def handle_session_file(request,f):
    jdata = json.load(f)
    # Read the json file into database structure
    # Load Session from json file

    new_session = Session.objects.filter(dateTime=jdata['date']).first()

    if new_session:
        messages.error(request, 'Session ' + f.name + ' is already on file! ')
        return render(request, 'VESessions_app/session_load.html')
    else:

            teamIn = jdata['team']
            teamLead = jdata['teamLead']
            statsIn = jdata['stats']
            newCountsIn = statsIn['new_counts']
            upgradeCountsIn = statsIn['upgrade_counts']
            elementsCountsIn = statsIn['elementCounts']
            passedIn = elementsCountsIn['passed']
            failedIn = elementsCountsIn['failed']
            vesIn = jdata['VEs']


            new_session = Session.objects.create(
            # Move form data into session
            dateTime = jdata['date'],
            teamId = teamIn['teamId'],
            teamName = teamIn['name'],
            teamLeadCall = teamLead['call'],
            teamLeadName = teamLead['name'],
            totalNew = statsIn['total_new'],
            totalUpgrade = statsIn['total_upgrade'],
            newTechCount = newCountsIn['tech'],
            newGeneralCount = newCountsIn['general'],
            newExtraCount = newCountsIn['extra'],
            upgradeTechCount = upgradeCountsIn['tech'],
            upgradeGeneralCount = upgradeCountsIn['general'],
            upgradeExtraCount = upgradeCountsIn['extra'],
            techPassed = passedIn['tech'],
            generalPassed = passedIn['general'],
            extraPassed = passedIn['extra'],
            techFailed = failedIn['tech'],
            generalFailed = failedIn['general'],
            extraFailed = failedIn['extra'])
            #new_session.save()
            messages.success(request, "Session " + str(jdata['date']) + " Stored")
            # Load Ve's, update session count for being in session and signing
            vi = 0
            for v in vesIn:
                vin = vesIn[vi]
                callIn = vin['call']
                new_ves = ves.objects.filter(veCall=callIn).first()
                if new_ves:
                    new_ves.veSessionCount = new_ves.veSessionCount + 1
                    new_ves.save()
                vi = vi + 1

            # Load Applicants
            data = jdata['applicants']
            x = 0           # used as index of applicants in json file
            for a in data:
            # Load Applicants from json file
                applicantsIn = data[x]

                sdata = applicantsIn['signingVes']
                frnIn = applicantsIn['frn']
                licenseClassIn = ""
                if applicantsIn['licenseClass'] == 'tech':
                    licenseClassIn = "Technician"
                if applicantsIn['licenseClass'] == 'gen':
                    licenseClassIn = "General"
                if applicantsIn['suffix'] == 'null':
                    applicantsIn['suffix'] =''

                existing_applicant = Applicant.objects.filter(frn=frnIn).first()
                if existing_applicant:
                    existing_applicant.email = applicantsIn['email']
                    existing_applicant.address1 = applicantsIn['addr']
                    existing_applicant.city = applicantsIn['city']
                    existing_applicant.state = applicantsIn['state']
                    existing_applicant.zip_code = applicantsIn['zipcode']
                    existing_applicant.callsign = applicantsIn['callsign']
                    existing_applicant.licenseClass= licenseClassIn
                    appid = existing_applicant.pk
                    existing_applicant.save()
                    messages.success(request, "Existing Applicant updated, FRN: " +
                        frnIn + " " + applicantsIn['firstname'] + " " + applicantsIn['lastname'])

                else:
                    applicant=Applicant.objects.create(
                    frn = applicantsIn['frn'],
                    first_name = applicantsIn['firstname'],
                    middle_initial = applicantsIn['middle'],
                    last_name = applicantsIn['lastname'],
                    suffix = applicantsIn['suffix'],
                    email = applicantsIn['email'],
                    address1 = applicantsIn['addr'],
                    city = applicantsIn['city'],
                    state = applicantsIn['state'],
                    zip_code = applicantsIn['zipcode'],
                    callsign= applicantsIn['callsign'],
                    licenseClass= licenseClassIn)
                    applicant.session.add(new_session)
                    appid = applicant.pk
                    #applicant.save()
                    messages.success(request, "Applicant added, FRN: " +
                        frnIn + " " + applicantsIn['firstname'] + " " + applicantsIn['lastname'])
                # Load Exams
                edata = applicantsIn['exams']
                fdata = applicantsIn['flags']
                print("appid = " + str(appid))
                ex = 0
                for e in edata:
                    examIn = edata[ex]
                    exam = Exam.objects.create(
                    type = examIn['type'],
                    testPool = examIn['testPool'],
                    testId = examIn['testId'],
                    element = examIn['element'],
                    startedBy = examIn['startedBy'],
                    startedAt = examIn['startedAt'],
                    stoppedBy = examIn['stoppedBy'],
                    stoppedAt = examIn['stoppedAt'],
                    passed = examIn['passed'],


                    # Load Flags
                    signed = fdata['signed'],
                    closed = fdata['closed'],
                    change_call = fdata['changeCall'],
                    change_name = fdata['changeName'],
                    change_address = fdata['changeAddress'],
                    has_felony = fdata['hasFelony'],
                    should_renew = fdata["shouldRenew"],
                    # Update VE's signed  and count


                    veSignCall1 = sdata[0]['call'],
                    veSignName1 = sdata[0]['name'],
                    veSignCall2 = sdata[1]['call'],
                    veSignName2 = sdata[1]['name'],
                    veSignCall3 = sdata[2]['call'],
                    veSignName3 = sdata[2]['name'],
                    sessionDateTime = jdata['date'],
                    applicant_id = appid)

                    #exam.save()
                    messages.success(request, 'Exam record added')
                    ex = ex + 1
                    ves_sign = ves.objects.filter(veCall=sdata[0]['call']).first()
                    if ves_sign:
                        ves_sign.veSignCount = ves_sign.veSignCount + 1
                        ves_sign.save()

                    ves_sign = ves.objects.filter(veCall=sdata[1]['call']).first()
                    if ves_sign:
                        ves_sign.veSignCount = ves_sign.veSignCount + 1
                        ves_sign.save()

                    ves_sign = ves.objects.filter(veCall=sdata[2]['call']).first()
                    if ves_sign:
                        ves_sign.veSignCount = ves_sign.veSignCount + 1
                        ves_sign.save()

                x = x + 1
    return render(request, "VESessions_app/home.html")


class ApplicantList(ListView):
    """ List Applicants """
    model = Applicant
    ordering = "last_name"
    paginate_by = 20

class ApplicantUpdate(UpdateView):
    model = Applicant
    fields = '__all__'
    success_url = reverse_lazy('success')

@login_required
def applicant_load(request):
    "Route to loading ExamTools Applicant file"
    if request.method == 'POST':
        form = LoadApplicantForm(request.POST, request.FILES)
        if form.is_valid():
            f = request.FILES["file"]
            filename= f.name
            if filename.endswith('.json'):
                handle_applicant_file(request, request.FILES["file"])
            else:
                messages.error(request, "File is not a json")
                return render(request, "VESessions_app/applicant_load.html", {"form": form})
    else:
        form=LoadApplicantForm()
    return render(request, "VESessions_app/applicant_load.html", {"form": form})

@login_required
def applicant_add(request):
    return render(request, "VESessions_app/applicant_add.html")

@login_required
def applicant_retrieve(request, pk):
    applicant=Applicant.objects.filter(frn=pk).first()
    exams=Exam.objects.filter(applicant=applicant.frn)
    if applicant:
        return render(request, 'VESessions_app/applicant_retrieve.html', {"applicant":applicant, "exams":exams})
    else:
        messages.success("Applicant record not found!")
        return render(request, 'VESessions_app/applicant_retrieve.html', {"applicant":applicant})

@login_required
def applicant_update(request):
    return render(request, "VESessions_app/applicant_update.html")

@login_required
def applicant_delete(request):
    return render(request, "VESessions_app/applicant_delete.html")

@login_required
def applicant_search(request):
    if request.method == 'POST':
        searched = request.POST['searched']
        applicant = Applicant.objects.filter(last_name__contains=searched).all()
        return render(request, 'VESessions_app/applicant_search.html', {'searched':searched, 'applicant':applicant})
    else:
        return render(request, 'VESessions_app/applicant_search.html', {})

@login_required
@transaction.atomic
def handle_applicant_file(request, f):
    jdata = json.load(f)
    # Load Applicants
    data = jdata['applicants']
    x = 0           # used as index of applicants in json file
    for a in data:
        # Load Applicants from json file
        applicantsIn = data[x]

        frnIn = applicantsIn['frn']
        licenseClassIn = ""
        if applicantsIn['licenseClass'] == 'tech':
            licenseClassIn = "Technician"
        if applicantsIn['licenseClass'] == 'gen':
            licenseClassIn = "General"
        if applicantsIn['suffix'] == 'null':
            applicantsIn['suffix'] =''
        existing_applicant = Applicant.objects.filter(frn=frnIn).first()
        if existing_applicant:
            existing_applicant.email = applicantsIn['email']
            existing_applicant.address1 = applicantsIn['addr']
            existing_applicant.city = applicantsIn['city']
            existing_applicant.state = applicantsIn['state']
            existing_applicant.zip_code = applicantsIn['zip']
            existing_applicant.callsign = applicantsIn['callsign']
            existing_applicant.phone = applicantsIn['phone']
            existing_applicant.licenseClass= licenseClassIn
            existing_applicant.save()
            messages.success(request, "Existing Applicant updated, FRN: " +
                frnIn + " " + applicantsIn['firstname'] + " " + applicantsIn['lastname'])
        else:
            applicant=Applicant.objects.create(
            frn = applicantsIn['frn'],
            first_name = applicantsIn['firstname'],
            middle_initial = applicantsIn['middle'],
            last_name = applicantsIn['lastname'],
            suffix = applicantsIn['suffix'],
            email = applicantsIn['email'],
            address1 = applicantsIn['addr'],
            city = applicantsIn['city'],
            state = applicantsIn['state'],
            zip_code = applicantsIn['zip'],
            phone = applicantsIn['phone'],
            callsign= applicantsIn['callsign'],
            licenseClass= licenseClassIn)
            messages.success(request, "Applicant added, FRN: " +
                frnIn + " " + applicantsIn['firstname'] + " " + applicantsIn['lastname'])
    return render(request, "VESessions_app/home.html")



class VEList(ListView):
    """ List VEs"""
    model = ves
    ordering = "veLastName"
    paginate_by = 20

class VEAdd(CreateView):
    model = ves
    fields = '__all__'
    success_url = reverse_lazy('success')

class VEUpdate(UpdateView):
    model = ves
    fields = '__all__'
    success_url = reverse_lazy('success')


class VEDetail(DetailView):
    model = ves
    context_object_name = 'VE'


class VEDelete(DeleteView):
    model = ves
    fields = '__all__'
    success_url = reverse_lazy('success')

@login_required
def ve_stats(request):
    " Route to retrive VE Stats"
    if request.method == 'POST':
        form= VEStatsForm(request.POST)

        callsign = request.POST.get("callsign")
        print("Callsign in = " + str(callsign))
        ve = ves.objects.filter(veCall = callsign).first()
        return render(request, "VESessions_app/ve_stats.html", {"ve":ve})
    else:
        form=VEStatsForm
        return render(request, "VESessions_app/ve_stats.html", {"form":form})

@login_required
def ve_search(request):
    if request.method == 'POST':
        searched = request.POST['searched']
        veFN = ves.objects.filter(veFirstName__contains=searched).all()
        veLN = ves.objects.filter(veLastName__contains=searched).all()
        veC = ves.objects.filter(veCall__contains=searched).all()
        return render(request, 'VESessions_app/ve_search.html', {'searched':searched, 'veFN':veFN, 'veLN':veLN, 'veC':veC})
    else:
        return render(request, 'VESessions_app/ve_search.html', {})


@login_required
def ve_retrieve(request, pk):
    ve=ves.objects.get(pk=pk)
    form=vesForm
    return render(request, "VESessions_app/ve_retrieve.html",{"form":form,"ve":ve})



@login_required
def ve_load_csv(request):
    "Route to loading VEs from a csv file"
    if request.method == 'POST':
        form = LoadVeCsvForm(request.POST, request.FILES)
        if form.is_valid():
            f = request.FILES["file"]
            filename= f.name
            if filename.endswith('.csv'):
                handle_cvs_file(request, request.FILES["file"])
            else:
                messages.error(request, "File is not a spreadsheet csv")
                return render(request, "VESessions_app/ve_load_csv.html", {"form": form})

    else:

        form=LoadVeCsvForm()
    return render(request, "VESessions_app/ve_load_csv.html", {"form": form})

@login_required
@transaction.atomic
def handle_cvs_file(request,f):
    # Open the csv file
    file = f.read().decode('utf-8').splitlines()
    reader = csv.DictReader(file)
    veCount = 0

    # Create a VE record for each row in the file.
    for row in reader:
        new_ves = ves.objects.filter(veCall=row['Call Sign'])

        if new_ves:
            messages.error(request, row['Call Sign'] + "already on file.")
        else:
            new_ves = ves.objects.create(
            veCall = row['Call Sign'],
            veLicenseClass = row['Class'],
            veLicenseExpiration = row['Expiration'],
            veFRN = row['FRN'],
            veLastName = row['Name'],
            veSessionCount = 0,
            veSignCount = 0,
            veNumber = row['VE Number'],
            veAddress = row['Address as shown on license'],
            vePhone = row['Phone'],
            batPhone = row['Patriot Bat Phone'],
            hhline = row['Hamshack Hotline'],
            hoip = row['HOIP'],
            veEmail = row['email'],
            veAffiliation = row['Affiliation '],
            veDateJoined = row['Date Joined'],
            clubMember = row['PRC Club Member? Y/N'],
            veNotes = row['Notes'],
            veAddedExamTools = row['Added to PARC-US Team in ExamTools?'],
            veActive = False,
            veAnchorage = False,
            veCentralAlabama = False,
            veGEARS = False,
            veGLAARG = False,
            veJefferson = False,
            veLaurel = False,
            veMRAC = False,
            veMoKAN = False,
            veSandarc = False,
            veSunnyvale = False,
            veW4VEC = False,
            veW5YI = False,
            veWCAR = False,
            )
            #new_ves.save()

            veCount = veCount + 1
            messages.success(request, row['Call Sign'] + ' stored in database')
    messages.success(request, str(veCount) + " stored...")
    return render(request, "VESessions_app/home.html")


def user_add(request):
    """ Add user """
    form = SignUpForm()
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, ("User added successfully..."))
            return redirect('home')
        else:
            messages.error(request, ("Form not valid, please try again..."))
            return render(request, "VESessions_app/user_add.html", { })
    else:
        return render(request, "VESessions_app/user_add.html", {'form':form})
