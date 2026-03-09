from django import forms
from django.forms import ModelForm
#from deploiement.models import Agences, Articles, Equipements
from deploiement.models import *
from equipement.models import *
from equipement.models import *

#from django import forms
from django.forms import ModelForm, TextInput, DateInput, BooleanField, NumberInput, Select, CheckboxInput, FileField, FileInput
from filtered_form.forms import FilteringForm



class ArticleForm(ModelForm):
    sfamille = forms.ModelChoiceField(queryset = Sfamilles.objects.all().order_by('name'))
    # lienphoto = forms.FileField(required=False)

    class Meta:
        model = Articles
        # fields='__all__'

        fields = ('sfamille', 'name', 'marque', 'modele', 'ordre', 'lienphoto'  )
        widgets = {
                'sfamille': Select(attrs={
                    'class': "form-control",
                    'style': 'max-width: 300px;',
                    }) ,        
                'marque': TextInput(attrs={
                    'class': "form-control",
                    'style': 'max-width: 300px;',
                    }) ,                 
                'modele': TextInput(attrs={
                    'class': "form-control",
                    'style': 'max-width: 300px;',
                    }) , 
                'ordre': NumberInput(attrs={
                    'class': "form-control",
                    'style': 'max-width: 100px;',
                    }) ,     
                'lienphoto': FileInput(attrs={
                    'class': "form-control",
                    'style': 'max-width: 500px;',
                    }) ,                                                      
            }

  

class BookForm(forms.Form):
    name = forms.CharField(max_length=100)
    #authors = forms.ModelMultipleChoiceField(queryset=Agences.objects.all())


class EquipementForm(ModelForm):
    #agence = forms.ModelMultipleChoiceField(queryset=Agences.objects.all())
    # agence = forms.ModelChoiceField(queryset=Agences.objects.filter(region=10)  )

    class Meta:
        model=Equipements
        fields = ('cab','nserie', 'date_affectation'  )
        # agence = forms.Select(widget=forms.HiddenInput())
        
        widgets = {
            'article': Select(attrs={
                'class': "form-control", 
                'style': 'max-width: 400px;  ',
                }),                
            'cab': TextInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 200px;',
                }),
            'nserie': TextInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 200px;',
                }),
            'date_affectation': DateInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 150px;',
                'type': 'date'
                }),
         }

        # def __init__(self, *args, **kwargs):
        # super(MyModelForm, self).__init__(*args, **kwargs)
        # self.fields['article'].queryset = self.fields['article'].queryset.order_by('article.name')


              # widgets = {
        #     'lienphoto': Select(attrs={
        #         'class': "form-control",
        #         'style': 'max-width: 300px;',
        #         'type': 'Select'
        #         }),  
        #     'marque': TextInput(attrs={
        #         'class': "form-control", 
        #         'style': 'max-width: 150px;',
        #         }),

        #     'modele': TextInput(attrs={
        #         'class': "form-control", 
        #         'style': 'max-width: 150px;',
        #         }),
        #     'lienphoto': FileField(attrs={
        #         'class': "form-control", 
        #         'style': 'max-width: 150px;',
        #         }),
        #  }