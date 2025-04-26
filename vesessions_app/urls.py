""" App urls """

from django.urls import path
from . import views
from .views import VEList, VEDetail, VEUpdate, VEAdd, VEDelete, SessionList, SessionUpdate, ApplicantList, ApplicantUpdate
from django.contrib.auth.views import LogoutView, PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView,  PasswordResetCompleteView




urlpatterns = [
    path('', views.home, name="home"),
    path('k8qik', views.k8qik, name="k8qik"),
    path('success', views.success, name='success'),

    path("session_load", views.session_load, name="session_load"),
    path("session_list", SessionList.as_view(), name="session_list"),
    path('session_update/<int:pk>/', SessionUpdate.as_view(), name= 'session_update'),
    path('session_retrieve/<int:id>/',views.session_retrieve,name='session_retrieve'),
    path('session_search', views.session_search, name= 'session_search'),

    path("applicant_load", views.applicant_load, name="applicant_load"),
    path("applicant_list", ApplicantList.as_view(), name="applicant_list"),
    path("applicant_add", views.applicant_add, name="applicant_add"),
    path('applicant_retrieve/<pk>/',views.applicant_retrieve,name='applicant_retrieve'),
    path("applicant_update/<pk>/", ApplicantUpdate.as_view(), name="applicant_update"),
    path("applicant_delete", views.applicant_delete, name="applicant_delete"),
    path('applicant_search', views.applicant_search, name= 'applicant_search'),

    path('ve_list', VEList.as_view(), name='ve_list'),
    path("ve_add/", VEAdd.as_view(), name="ve_add"),
    path('ve_retrieve/<int:pk>/',views.ve_retrieve,name='ve_retrieve'),
    path('ve_update/<int:pk>/', VEUpdate.as_view(), name= 've_update'),
    path('ve_delete/<int:pk>/', VEDelete.as_view(), name= 've_delete'),
    path("ve_stats", views.ve_stats, name="ve_stats"),
    path("ve_load_csv", views.ve_load_csv, name="ve_load_csv"),
    path('ve_search', views.ve_search, name= 've_search'),

    path('user_add', views.user_add, name= 'user_add'),


    path('accounts/password_reset', PasswordResetView.as_view(template_name='registation/password_reset.html'),name='password-reset'),
    path('password-reset/done/', PasswordResetDoneView.as_view(template_name='registation/password_reset_done.html'),name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/', PasswordResetConfirmView.as_view(template_name='registation/password_reset_confirm.html'),name='password_reset_confirm'),
    path('password-reset-complete/',PasswordResetCompleteView.as_view(template_name='registation/password_reset_complete.html'),name='password_reset_complete'),

]
