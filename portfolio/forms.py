from django import forms
from .models import Offers

class JoinVacancy(forms.ModelForm):
    class Meta:
        model = Offers
        fields = ['company_name', 'email', 'phone_number', 'message']
