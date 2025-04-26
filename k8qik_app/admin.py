from django.contrib import admin

from django.contrib.auth.admin import UserAdmin as AuthUserAdmin
from django.contrib.auth.models import User
from k8qik_app.models import Member, SilentKeys, Links, RagChewer

# Register your models here.

# Define an inline admin descriptor for Member model
# which acts a bit like a singleton
class MemberInline(admin.StackedInline):
  model = Member
  can_delete = False


# Define a new User admin
class UserAdmin(AuthUserAdmin):
  #inlines= [MemberInline]
  def add_view(self, *args, **kwargs):
    self.inlines = []
    return super(UserAdmin, self).add_view(*args, **kwargs)

  def change_view(self, *args, **kwargs):
    self.inlines = [MemberInline]
    return super(UserAdmin, self).change_view(*args, **kwargs)


#####################################
# K8QIK app models
#####################################


class SilentKeysAdmin(admin.ModelAdmin):
  model = SilentKeys
  list_display = ['name', 'passed_date']

class LinksAdmin(admin.ModelAdmin):
  model = Links
  list_display=['description']

class RagChewerAdmin(admin.ModelAdmin):
  model = RagChewer
  list_display =['date']


# Re-register UserAdmin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


admin.site.site_header = 'K8QIK Administration'
admin.site.site_title='K8QIK'

admin.site.register(SilentKeys, SilentKeysAdmin)
admin.site.register(Links, LinksAdmin)
admin.site.register(RagChewer, RagChewerAdmin)
