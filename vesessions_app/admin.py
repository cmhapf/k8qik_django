from django.contrib import admin
from .models import Exam, Applicant, Session, ves

# Register your models here.


class ExamAdmin(admin.ModelAdmin):
    model = Exam


class ApplicantAdmin(admin.ModelAdmin):
    model = Applicant
    list_display = ['first_name', 'middle_initial', 'last_name']

class SessionAdmin(admin.ModelAdmin):
    model = Session
    list_display =['dateTime']

class vesAdmin(admin.ModelAdmin):
    model = ves
    list_display = ['veFirstName', 'veLastName', 'veCall']


admin.site.register(Exam, ExamAdmin)
admin.site.register(Applicant, ApplicantAdmin)
admin.site.register(Session, SessionAdmin)
admin.site.register(ves, vesAdmin)
