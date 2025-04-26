from django import forms
from django.db import models
from .models import SwapMeet


class SwapmeetForm(forms.Form):

    contact_name = forms.CharField(label="Contact Name", max_length=50)
    contact_email = forms.EmailField(label="Email")
    contact_phone = forms.CharField(label="Phone", max_length=12)
    item_name = forms.CharField(label="Item",max_length=50)
    item_description = forms.CharField(label="Description",max_length=200, widget=forms.Textarea)
    asking_price = forms.IntegerField(label="Asking Price", required=False)
    image = forms.ImageField(label="Image", required=False)
    sold = forms.BooleanField(label='Sold', required=False)


class SwapUpdateForm(forms.Form):
    contact_name = forms.CharField(label="Contact Name", max_length=50)
    contact_email = forms.EmailField(label="Email")
    contact_phone = forms.CharField(label="Phone", max_length=12)
    item_name = forms.CharField(label="Item",max_length=50)
    item_description = forms.CharField(label="Description",max_length=200, widget=forms.Textarea)
    asking_price = forms.IntegerField(label="Asking Price", required=False)
    image = forms.ImageField(label="Image", required=False)
    sold = forms.BooleanField(label='Sold', required=False)

    def __repr__(self):
        return f"Swapmeet('{self.call_sign}', '{self.contact_name}', '{self.contact_email}', '{self.contact_phone}', '{self.item_name}', '{self.item_description}', '{self.asking_price}', '{self.image}', '{self.create_date}', '{self.sold}')"
