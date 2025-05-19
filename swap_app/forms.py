from django import forms
from django.db import models
from .models import SwapMeet
from django.forms import TextInput, EmailInput, Textarea, FileInput, NullBooleanSelect, ClearableFileInput


class SwapmeetForm(forms.ModelForm):

    class Meta:
      model = SwapMeet
      fields = ['contact_name', 'contact_email', 'contact_phone', 'item_name', 'item_description', 'asking_price', 'image', 'sold']
      widgets = {
          'contact_name': TextInput(attrs={
              'class': "form-control",
              'style': 'max-width: 500px;',
              'placeholder': 'Your Name'
              }),
          'contact_email': EmailInput(attrs={
              'class': "form-control",
              'style': 'max-width: 500px;',
              'placeholder': 'Your Email Address'
              }),
          'contact_phone': TextInput(attrs={
              'class': "form-control",
              'style': 'max-width: 300px;',
              'placeholder': 'Your  Phone Number'
              }),
          'item_name': TextInput(attrs={
              'class': "form-control",
              'style': 'max-width: 300px;',
              'placeholder': 'Item Name'
              }),
          'item_description':Textarea(attrs={
              'class': "form-control",
              'style': 'max-width: 2000px;',
              'placeholder': 'Item Description'
              }),
          'asking_price':TextInput(attrs={
              'class': "form-control",
              'style': 'max-width: 300px;',
              'placeholder': 'Asking Price'
              }),
          'image': FileInput(attrs={
              'class': "form-control",
              'style': 'max-width: 500px;',
              'placeholder': 'Image'
              }),
                          "sold": NullBooleanSelect(attrs={
              'class': "form-control",
              'style': 'max-width: 100px;',
            }),
          }


class SwapUpdateForm(forms.ModelForm):
    class Meta:
      model = SwapMeet
      fields = ['contact_name', 'contact_email', 'contact_phone', 'item_name', 'item_description', 'asking_price', 'image', 'sold']
      widgets = {
          'contact_name': TextInput(attrs={
              'class': "form-control",
              'style': 'max-width: 500px;',
              'placeholder': 'Your Name'
              }),
          'contact_email': EmailInput(attrs={
              'class': "form-control",
              'style': 'max-width: 500px;',
              'placeholder': 'Your Email Address'
              }),
          'contact_phone': TextInput(attrs={
              'class': "form-control",
              'style': 'max-width: 300px;',
              'placeholder': 'Your  Phone Number'
              }),
          'item_name': TextInput(attrs={
              'class': "form-control",
              'style': 'max-width: 300px;',
              'placeholder': 'Item Name'
              }),
          'item_description':Textarea(attrs={
              'class': "form-control",
              'style': 'max-width: 2000px;',
              'placeholder': 'Item Description'
              }),
          'asking_price':TextInput(attrs={
              'class': "form-control",
              'style': 'max-width: 300px;',
              'placeholder': 'Asking Price'
              }),
          'image': ClearableFileInput(attrs={
              'class': "form-control",
              'style': 'max-width: 500px;',
              'placeholder': 'Image'
              }),
            "sold": NullBooleanSelect(attrs={
              'class': "form-control",
              'style': 'max-width: 100px;',
            }),
          }
