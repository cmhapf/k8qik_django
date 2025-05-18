from django.urls import path
from . import views
from .views import SwapList

urlpatterns = [
    path('', views.index, name="index"),
    path('add_item/', views.add_item, name='add_item'),
    path('view_item/<int:pk>', views.view_item, name= "view_item"),
    path('itemlist', views.itemlist, name='itemlist'),
    path('swapmeet_list/', SwapList.as_view(), name="swapmeet_list"),
    path('update_item/<int:pk>', views.update_item, name='update_item'),
]
