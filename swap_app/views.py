import datetime
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.generic.list import ListView
from django.contrib import messages
from .models import SwapMeet
from .forms import SwapmeetForm, SwapUpdateForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, get_user_model,login

User = get_user_model()

def index(request):
  return render(request, "swap_app/index.html")

@login_required
def add_item(request):
  if request.user.is_authenticated:
      username= request.user.username
      firstname=request.user.first_name
      email=request.user.email
  if request.method =="POST":

    form = SwapmeetForm(request.POST, request.FILES)

    if form.is_valid():
      swapmeet= SwapMeet()
      swapmeet.call_sign = username
      swapmeet.contact_name = form.cleaned_data["contact_name"]
      swapmeet.contact_email = form.cleaned_data["contact_email"]
      swapmeet.contact_phone = form.cleaned_data["contact_phone"]
      swapmeet.item_name = form.cleaned_data["item_name"]
      swapmeet.item_description = form.cleaned_data["item_description"]
      swapmeet.asking_price = form.cleaned_data["asking_price"]
      swapmeet.image = form.cleaned_data["image"]
      swapmeet.create_date = datetime.date.today()
      swapmeet.sold = form.cleaned_data["sold"]
      swapmeet.save()
      messages.success(request, "Swap record added....good luck!")
      return render(request, 'swap_app/add_item.html', {'form':form})
    else:
      form = SwapmeetForm(request.POST)
      messages.error(request, "The data on the form did not validate.")
      return render(request, 'swap_app/add_item.html', {'form':form})
  initial = {'contact_name': firstname,
            'contact_email': email,
   }
  form=SwapmeetForm(initial=initial)

  return render(request, 'swap_app/add_item.html', {'form':form})


def view_item(request,pk):
  vitem=SwapMeet.objects.get(id=pk)
  price=str(vitem.asking_price)
  return render(request, "swap_app/view_item.html", {"vitem":vitem, "price":price})




@login_required
def itemlist(request):
    if request.user.is_authenticated:
      user= request.user.username
    itemslist=SwapMeet.objects.filter(call_sign=user)
    return render(request, "swap_app/itemlist.html", {"itemslist":itemslist})

class SwapList(ListView):
  model = SwapMeet
  ordering = 'create_date'

@login_required
def update_item(request,pk):
  sitem=SwapMeet.objects.get(id=pk)

  if request.method =="POST":
    swapform = SwapUpdateForm(request.POST, request.FILES)
    if swapform.is_valid():

      sitem.contact_name = swapform.cleaned_data["contact_name"]
      sitem.contact_email = swapform.cleaned_data["contact_email"]
      sitem.contact_phone = swapform.cleaned_data["contact_phone"]
      sitem.item_name = swapform.cleaned_data["item_name"]
      sitem.item_description = swapform.cleaned_data["item_description"]
      sitem.asking_price = swapform.cleaned_data["asking_price"]
      if swapform.cleaned_data["image"]:
        sitem.image = swapform.cleaned_data["image"]
      sitem.sold = swapform.cleaned_data["sold"]
      sitem.save()
      messages.success(request, "You item has been updated....")
      initial = {'contact_name':sitem.contact_name,
             'contact_email':sitem.contact_email,
             'contact_phone':sitem.contact_phone,
             'item_name':sitem.item_name,
             'item_description':sitem.item_description,
             'asking_price':sitem.asking_price,
             'image':sitem.image,
             'sold':sitem.sold,}
      form=SwapUpdateForm(initial=initial)
      return render(request, "swap_app/update_item.html", {'form':form})

    else:
      swapform = SwapUpdateForm(request.POST)
      messages.error(request, "The data on the form did not validate.")
      return render(request, 'swap_app/update_item.html', {'swapform':swapform})

  initial = {'contact_name':sitem.contact_name,
             'contact_email':sitem.contact_email,
             'contact_phone':sitem.contact_phone,
             'item_name':sitem.item_name,
             'item_description':sitem.item_description,
             'asking_price':sitem.asking_price,
             'image':sitem.image,
             'sold':sitem.sold,}
  form=SwapUpdateForm(initial=initial)
  return render(request, 'swap_app/update_item.html', {'form':form, 'sitem':sitem})
