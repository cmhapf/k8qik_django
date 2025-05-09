from django import forms
from django.contrib.auth.models import User
from .models import Member, RagChewer, Event, EventImages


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
      'date': forms.DateInput(attrs={'type': 'date'})
        }

	def __init__(self, *args, **kwargs):
		super(LoadRagChewerForm, self).__init__(*args, **kwargs)

	def clean_rag_file_name(self):
		rag_file_name = self.cleaned_data['rag_file_name']
		valid_extensions = ['pdf']
		extension = rag_file_name.rsplit('.', 1)[1].lower()
		if extension not in valid_extensions:
			raise forms.ValidationError('The given file name is not a pdf file.')
		return rag_file_name

class MultipleFileInput(forms.ClearableFileInput):
	allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result

class EventPhotosForm(forms.Form):
		files = MultipleFileField()

class EventLoadForm(forms.ModelForm):
	class	Meta:
		model = Event
		fields = ("name", "event_date", "description")
		widgets = {
      'event_date': forms.DateInput(attrs={'type': 'date'})
    }


class LoadMembershipForm(forms.Form):
  """ Form prompts for Membership CSV  file to load Session Data"""
  file = forms.FileField(label="Membership File")

License_Choices=(
	("Technician", "Technician"),
	("General", "General"),
	("Extra", "Extra"),
)

class LoadQuestionForm(forms.Form):
  """ Form prompts for Question CSV  file to load Session Data"""
  file = forms.FileField(label="Question Pool File")
  license_class=forms.ChoiceField(choices=License_Choices)
