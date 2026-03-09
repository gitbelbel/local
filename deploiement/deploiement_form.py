from django.forms import ModelForm
from .models import Deploiements

#from django import forms
from django.forms import ModelForm, TextInput, DateInput, BooleanField, NumberInput, Select, CheckboxInput


#####
# from crispy_forms.helper import FormHelper
from django import forms
# from crispy_forms.layout import Layout, Div, Submit, HTML, Button, Row, Field
# from crispy_forms.bootstrap import AppendedText, PrependedText, FormActions


class DeploiementForm(ModelForm):
    # valide = forms.CheckboxInput()

    # valide = forms.CheckboxInput(
    #     widget = forms.CheckboxInput,
    #     help_text = "<strong>Note:</strong> Labels surround all the options for much larger click areas and a more usable form.",
    # )


    class Meta:
        model = Deploiements
        # fields='__all__'
        fields = ('name', 'datedep', 'nouveaute',  'nb_agence'  )  
        labels = {
            "name":  "Intitulé:",
            "datedep": "Date du déploiement:",
            "nb_agence": "Nombre d'agences concernées:",
            "nouveaute": "Nouveauté:",}

        widgets = {
            'name': TextInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 400px;',
                'label': "Intitulé:",
                'label': "Intitulé:",
                }),
            'datedep': DateInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 300px;',
                'type': 'date'
                }),
            'nb_agence': TextInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 50px;',
                }),               
            'nouveaute': TextInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 300px;',
                }),

        }

# Uni-form

#   class Meta:
#         model=Deploiements
#         #fields='__all__'
#         fields = ('name', 'datedep', 'nouveaute',  'nb_agence'  )
#         widgets = {
#             'name': TextInput(attrs={
#                 'class': "form-control", 
#                 'style': 'max-width: 300px;',
#                 }),

#             'datedep': DateInput(attrs={
#                 'class': "form-control", 
#                 'style': 'max-width: 150px;',
#                 'type': 'date'
#                 }),

#             'nouveaute': TextInput(attrs={
#                 'class': "form-control", 
#                 'style': 'max-width: 150px;',
#                 }),


#             'nb_agence': TextInput(attrs={
#                 'class': "form-control", 
#                 'style': 'max-width: 150px;',
#                 }),
#         }