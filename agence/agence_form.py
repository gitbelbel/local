from django import forms
from django.forms import ModelForm
#from deploiement.models import Agences
from deploiement.models import *
from equipement.models import *

#from django import forms
from django.forms import ModelForm, TextInput, DateInput, BooleanField, NumberInput, Select, CheckboxInput, FileField

class AgenceForm(ModelForm):
    class Meta:
        model=Agences
        #fields='__all__'
        fields = ('avatar' ,'codeagence', 'name', 'ip', 'dossier', 'etab', 'categ', 'axe' , 'statutagence', 'province', 'groupement', 'daseul', 'observation' )

        #name = Instances.CharField(widget=forms.TextInput(attrs={'placeholder': 'Name', 'style': 'width: 300px;'}))
        #valide = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder' :'Email', 'style': 'width: 300px;'}))
        widgets = {
            'codeagence': TextInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 150px;',
                }),

            'name': TextInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 300px;',
                }),

            'ip': TextInput(attrs={
                'class': "form-control", 
                'style': 'max-width: 150px;',
                }),

            'etab': Select(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                }),     

            'categ': Select(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                }), 

            'axe': Select(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                }), 

 
            'statutagence': Select(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                }), 

            'province': Select(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                }),
            'groupement': Select(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                }),
            
            'daseul': TextInput(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                 'type': 'CheckboxInput'
                }) ,
            
            'observation': TextInput(attrs={
                'class': "form-control",
                'style': 'max-width: 300px;',
                }) 
        }


class BookForm(forms.Form):
    name = forms.CharField(max_length=100)
    #authors = forms.ModelMultipleChoiceField(queryset=Agences.objects.all())


    #agence = forms.ModelMultipleChoiceField(queryset=Agences.objects.all())
    # agence = forms.ModelChoiceField(queryset=Agences.objects.filter(region=10)  )

    class Meta:
        model=Equipements
        fields = ('article', 'cab','nserie', 'date_affectation'  )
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