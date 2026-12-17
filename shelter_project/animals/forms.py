from django import forms
from django.forms import ModelForm
from .models import Animal


class AnimalForm(ModelForm):
    class Meta:
        model = Animal
        fields = ['name', 'species', 'age', 'description', 'photo', 'arrival_date']
        widgets = {'arrival_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')}