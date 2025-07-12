from django.contrib.auth.models import User
from django.db import models

####################
#  Custom user model
####################


class Member(models.Model):
    class pos(models.TextChoices):
        President = "President",
        Vice_President = "Vice-President",
        Secretary = "Secretary",
        Treasurer = "Treasurer",
        Activities_Manage = "Activities Manage",
        Trustee = "Trustee",
        Exam_Lead = "Exam Lead",
        Instructor = "Instructor",
        Editor = "Editor",
        Engineer = "Engineer",
        Public_Relations_Coordinator = "Public Relations Coordinator",
        Webmaster = "Webmaster"

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    address1 = models.CharField(max_length=50, blank=True, null=True)
    address2 = models.CharField(max_length=50, blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    state = models.CharField(max_length=30, blank=True, null=True)
    zip_code = models.CharField(max_length=10, blank=True, null=True)
    home_phone = models.CharField(max_length=15, blank=True, null=True)
    cell_phone = models.CharField(max_length=15, blank=True, null=True)
    position = models.CharField(
        choices=pos.choices, max_length=40, blank=True, null=True)
    ve = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

#######################################
# Silent Key
#####################################


class SilentKeys(models.Model):
    name = models.CharField(max_length=50)
    passed_date = models.DateField()
    image_name = models.ImageField(
        upload_to='uploads/sk/', null=True, blank=True)
    narrative = models.TextField(max_length=5000)

    class Meta:
        verbose_name_plural = 'Silent Keys'


#####################################
# Amatuer Radio Links
####################################
# Choice variables


class Links(models.Model):
    class cats(models.TextChoices):
        gov = "Government/Regulatory",
        soft = "Ham Radio Software",
        builders = "Maker / Builders",
        groups = "Ham Radio Groups",
        pubs = "Publications",
        weather = "Weather",
        arrl = "American Radio Relay League (ARRL)",
        safety = "Saftey",
        morse = "Morse Code",
        sdr = "SDR Hardware / Software",
        special = "Specialty Ham Links",
        dealer = "Dealers / Maufacturers",
        suggested = "Suggested by Site Users"

    classification = models.CharField(choices=cats.choices, max_length=50)
    description = models.CharField(max_length=50, null=True, blank=True)
    link_url = models.URLField(max_length=100)
    date_added = models.DateField()

    class Meta:
        verbose_name_plural = 'Links'


####################################
# Rag Chewer
####################################
class RagChewer(models.Model):
    date = models.DateField()
    rag_file_name = models.FileField(upload_to='uploads/ragchewer/')

    class Meta:
        verbose_name_plural = 'Rag Chewers'

###################################
# Equipment Photos
###################################


class Equipment(models.Model):
    name = models.CharField(max_length=100)
    create_date = models.DateField()
    photo = models.ImageField(upload_to='uploads/equipment/')
    description = models.TextField(max_length=5000)

    class Meta:
        verbose_name_plural = "Equipment"

###################################
# Event Photos   ##
###################################


class RecentEvent(models.Model):
    name = models.CharField(max_length=100)
    event_date = models.DateField(null=True, blank=True)
    description = models.TextField(max_length=2000, null=True, blank=True)
    create_date = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Recent Events"


class EventImages(models.Model):
    event = models.ForeignKey(RecentEvent, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='uploads/events/')


class TechQuestions(models.Model):
    quesion_id = models.CharField(max_length=6)
    correct = models.IntegerField()
    question = models.CharField(max_length=400)
    a = models.CharField(max_length=200)
    b = models.CharField(max_length=200)
    c = models.CharField(max_length=200)
    d = models.CharField(max_length=200)
    refs = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "Tech Questions"


class GeneralQuestions(models.Model):
    quesion_id = models.CharField(max_length=6)
    correct = models.IntegerField()
    question = models.CharField(max_length=400)
    a = models.CharField(max_length=200)
    b = models.CharField(max_length=200)
    c = models.CharField(max_length=200)
    d = models.CharField(max_length=200)
    refs = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "General Questions"


class ExtraQuestions(models.Model):
    quesion_id = models.CharField(max_length=6)
    correct = models.IntegerField()
    question = models.CharField(max_length=400)
    a = models.CharField(max_length=200)
    b = models.CharField(max_length=200)
    c = models.CharField(max_length=200)
    d = models.CharField(max_length=200)
    refs = models.CharField(max_length=200)

    class Meta:
        verbose_name_plural = "Extra Questions"


###################################
# K8QIK Calendar
###################################
class Event(models.Model):
    title = models.CharField(max_length=200)
    start = models.DateTimeField()
    end = models.DateTimeField()

    class Meta:
        verbose_name_plural = "Calendar Events"

    def __str__(self):
        return self.title
