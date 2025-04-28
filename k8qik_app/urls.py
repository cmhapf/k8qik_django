from django.urls import path
from . import views
from .views import SilentKeysList, MemberList, RagChewerList
from django.contrib.auth.views import PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView,  PasswordResetCompleteView

app_nam = 'k8qik_app'


urlpatterns = [
    path('', views.home, name="home"),

    # Radio operations
    path("radio_ops/radio_operations", views.radio_operations, name='radio_operations' ),
    path("radio_ops/repeaters", views.repeaters, name= "repeaters"),
    path("radio_ops/equipment", views.equipment, name= "equipment"),
    path("radio_ops/rep147", views.rep147, name= "rep147"),
    path("radio_ops/rep146", views.rep146, name= "rep146"),
    path("radio_ops/rep443", views.rep443, name= "rep443"),
    path("radio_ops/aprs", views.aprs, name= "aprs"),
    path("radio_ops/frequencies", views.frequencies, name= "frequencies"),
    path("radio_ops/nets", views.nets, name= "nets"),
    path("radio_ops/echolink", views.echolink, name= "echolink"),
    path("radio_ops/radio_operations", views.radio_operations, name= "radio_operations"),
    path("radio_ops/packet_freq", views.packet_freq, name= "packet_freq"),
    path("radio_ops/packet_software", views.packet_software, name= "packet_software"),
    path("radio_ops/wiresx", views.wiresx, name= "wiresx"),

    # Get License
    path("get_license/exam_sessions", views.exam_sessions, name= "exam_sessions"),
    path("get_license/training", views.training, name= "training"),

    # Radio Links
    path('radio_links/', views.radio_links, name= 'radio_links'),

    # Club Information
    path("club_info/docs", views.docs, name="docs"),
    path("silentkeys_list/", SilentKeysList.as_view(), name="silentkeys_list"),
    path("silent_key_detail/<int:id>/", views.silent_key_detail, name='silent_key_detail'),
    path("ragchewer_list", RagChewerList.as_view(), name="ragchewer_list"),
    path("ragchewer_detail/<int:id>/", views.ragchewer_detail, name='ragchewer_detail'),

    # Contact us
    path("contact_us/", views.contact_us, name="contact_us"),

    # Member Menu
    path("member_add/", views.member_add, name= "member_add"),
    path("member_list", MemberList.as_view(), name="member_list"),
    path('member_view/<int:id>/', views.member_view, name='member_view'),
    path("net_scripts", views.net_scripts, name= "net_scripts"),
    path("load_ragchewer", views.load_ragchewer, name='load_ragchewer'),


    path("swap_app/index", views.swap_meet, name="swap_meet"),

    # User Authorization Paths

    path("update_profile/", views.update_profile, name='update_profile'),




    path('accounts/password_reset',
        PasswordResetView.as_view(template_name='registation/password_reset.html'),
        name='password-reset'),
    path('password-reset/done/',
        PasswordResetDoneView.as_view(template_name='registation/password_reset_done.html'),
        name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/',
        PasswordResetConfirmView.as_view(template_name='registation/password_reset_confirm.html'),
        name='password_reset_confirm'),
    path('password-reset-complete/',
        PasswordResetCompleteView.as_view(template_name='registation/password_reset_complete.html'),
        name='password_reset_complete'),

]
