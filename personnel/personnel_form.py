from django.forms import ModelForm
from personnel.models import Personnelagences, Personnels, Fonctions
from django import forms
from django.forms import ModelForm, TextInput, DateInput, BooleanField, NumberInput, Select

from filtered_form.forms import FilteringForm



class PersonnelAgenceForm(ModelForm):

        class Meta:
            model = Personnelagences
            fields = '__all__'
            fields = ('personnel', 'deleted')
            exclude = ['agence', 'deleted']



class PersonnelForm(ModelForm):
    labels = {'fonction':'Fonction:', 'name':'Nom:', 'namepr': 'Prénom:'}    
    
    class Meta:
        model = Personnels
        fields = ( 'fonction', 'name', 'namepr', 'sexe')


class FonctionForm(ModelForm):

        class Meta:
            model = Fonctions
            fields = ('name', 'nameabr' )
