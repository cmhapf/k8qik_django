from django import forms
from django.contrib.auth.models import User
from .models import Member, RagChewer


class UserForm(forms.ModelForm):
	class Meta:
		model = User
		fields = ("first_name", "last_name", "email")

	def __init__(self, *args, **kwargs):
		super(UserForm, self).__init__(*args, **kwargs)

		self.fields['first_name'].widget.attrs['class'] = 'form-control'
		self.fields['first_name'].help_text = '<span class="form-text text-muted"><small>150 characters or fewer. Letters only.</small></span>'

		self.fields['last_name'].widget.attrs['class'] = 'form-control'
		self.fields['last_name'].help_text = '<span class="form-text text-muted"><small>150 characters or fewer. Letters only.</small></span>'

		self.fields['email'].widget.attrs['class'] = 'form-control'
		self.fields['email'].help_text = '<span class="form-text text-muted"><small>150 characters or fewer. Letters only.</small></span>'


class MemberForm(forms.ModelForm):
	class Meta:
		model=  Member
		fields = ("address1", "address2", "city", "state", "zip_code", "home_phone", "cell_phone")

	def __init__(self, *args, **kwargs):
		super(MemberForm, self).__init__(*args, **kwargs)

		self.fields['address1'].widget.attrs['class'] = 'form-control'
		self.fields['address1'].help_text = '<span class="form-text text-muted"><small>30 characters or fewer. Letters and digits only.</small></span>'

		self.fields['address2'].widget.attrs['class'] = 'form-control'
		self.fields['address2'].help_text = '<span class="form-text text-muted"><small>30 characters or fewer. Letters and digits only.</small></span>'

		self.fields['city'].widget.attrs['class'] = 'form-control'
		self.fields['city'].help_text = '<span class="form-text text-muted"><small>30 characters or fewer. Letters only.</small></span>'

		self.fields['state'].widget.attrs['class'] = 'form-control'
		self.fields['state'].help_text = '<span class="form-text text-muted"><small>30 characters or fewer. Letters only.</small></span>'

		self.fields['zip_code'].widget.attrs['class'] = 'form-control'
		self.fields['zip_code'].help_text = '<span class="form-text text-muted"><small>10 characters or fewer. Digits and - only.</small></span>'

		self.fields['cell_phone'].widget.attrs['class'] = 'form-control'
		self.fields['cell_phone'].help_text = '<span class="form-text text-muted"><small>12 characters or fewer. Digits and - only.</small></span>'

		self.fields['home_phone'].widget.attrs['class'] = 'form-control'
		self.fields['home_phone'].help_text = '<span class="form-text text-muted"><small>12 characters or fewer. Digits and - only.</small></span>'

class DateInput(forms.DateInput):
    input_type = 'date'

class LoadRagChewerForm(forms.ModelForm):
	class	Meta:
		model = RagChewer
		fields = ("date", "rag_file_name")
		widgets = {
      'date': DateInput()
        }

	def __init__(self, *args, **kwargs):
		super(LoadRagChewerForm, self).__init__(*args, **kwargs)
