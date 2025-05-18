from django.contrib import admin
from swap_app.models import SwapMeet



# Register your models here.
class SwapMeetAdmin(admin.ModelAdmin):
  model = SwapMeet
  list_display = ['call_sign', 'item_name']


admin.site.register(SwapMeet, SwapMeetAdmin)
