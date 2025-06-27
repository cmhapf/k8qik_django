# admin py app
from django.contrib import admin

from django.contrib.auth.admin import UserAdmin as AuthUserAdmin
from django.contrib.auth.models import User
from k8qik_app.models import Member, SilentKeys, Links, RagChewer, Equipment, RecentEvent, TechQuestions, GeneralQuestions, ExtraQuestions, Event

# Register your models here.

# Define an inline admin descriptor for Member model
# which acts a bit like a singleton


class MemberInline(admin.StackedInline):
    model = Member
    can_delete = False


# Define a new User admin
class UserAdmin(AuthUserAdmin):
    # inlines= [MemberInline]
    def add_view(self, *args, **kwargs):
        self.inlines = []
        return super(UserAdmin, self).add_view(*args, **kwargs)

    def change_view(self, *args, **kwargs):
        self.inlines = [MemberInline]
        return super(UserAdmin, self).change_view(*args, **kwargs)


# Re-register UserAdmin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

admin.site.site_header = 'K8QIK Administration'
admin.site.site_title = 'K8QIK'

#####################################
# K8QIK app models
#####################################


@admin.register(SilentKeys)
class SilentKeysAdmin(admin.ModelAdmin):
    model = SilentKeys
    list_display = ['name', 'passed_date']


@admin.register(Links)
class LinksAdmin(admin.ModelAdmin):
    model = Links
    list_display = ['classification', 'link_url', 'description',]


@admin.register(RagChewer)
class RagChewerAdmin(admin.ModelAdmin):
    model = RagChewer
    list_display = ['date', 'rag_file_name']


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'create_date']


@admin.register(RecentEvent)
class RecentEventAdmin(admin.ModelAdmin):
    list_display = ['name', 'create_date']


@admin.register(TechQuestions)
class TechQuestionsAdmin(admin.ModelAdmin):
    list_display = ['quesion_id', 'question']


@admin.register(GeneralQuestions)
class GeneralQuestionsAdmin(admin.ModelAdmin):
    list_display = ['quesion_id', 'question']


@admin.register(ExtraQuestions)
class ExtraQuestionsAdmin(admin.ModelAdmin):
    list_display = ['quesion_id', 'question']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    model = Event
    list_display = ['title', 'start', 'end']
