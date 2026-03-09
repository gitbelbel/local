from django import forms
from django.forms import ModelForm
from agence.models import Agences
from deploiement.models import Instances , Rectifs
from django.forms import ModelForm, TextInput, DateInput, BooleanField, NumberInput, Select, CheckboxInput, Textarea
from filtered_form.forms import FilteringForm



class InstanceForm(ModelForm):
    agence = forms.ModelChoiceField(queryset=Agences.objects.filter(region=10)  )

        # class Meta:
        # model=Instances
        #fields='__all__'

        # def __init__(self,  *args, **kwargs):
        #     super(InstanceForm, self).__init__(*args, **kwargs)
        #     self.fields['agence'].queryset = Agences.objects.filter(region_id=10)


    class Meta:
            model=Instances
            fields = ('agence', 'name',  'date_instance', 'priorite', 'observation' )

            widgets = {
                'agence': Select(attrs={
                    'class': "form-control",
                    'style': 'max-width: 300px;',
                    }),
                'name': TextInput(attrs={
                    'class': "form-control", 
                    'style': 'max-width: 300px;',               

                    }),
                'date_instance': DateInput(attrs={
                    'class': "form-control",
                    'style': 'max-width: 300px;',
                    'type': 'date'
                    }),
            
                'observation': TextInput(attrs={
                    'class': "form-control",
                    'style': 'max-width: 300px;'
                    }),           
                    
            }




class RectifForm(ModelForm):
        # applique = forms.BooleanField(required=False)
        applique = forms.BooleanField(widget=forms.CheckboxInput)
        # applique =   forms.BooleanField(label='Test Label')    

        class Meta:          
            model = Rectifs
            fields = ('name',  'detail' , 'applique')
            labels = {'name': 'Réctification:', 'applique': 'Validée'}
            widgets = {
                'name': TextInput(attrs={
                    'class': "form-control", 
                    'style': 'max-width: 1000px;',               

                    }),
                'detail': Textarea(attrs={
                    'class': "form-control", 
                    'style': 'max-width: 1000px;',               

                    })   
            }


#                 'applique' : TextInput(attrs={'class': 'required checkbox form-control'


        
# class InstanceForm333(FilteringForm):
#     agence = forms.ModelChoiceField(queryset=Agences.objects.filter(region=10)  )

#     class Meta:
#         model=Instances
#         #fields='__all__'
#         fields = ('agence', 'name',  'date_instance', 'priorite', 'observation' )

     
#     def __init__(self, agence, *args, **kwargs):
#         super(InstanceForm, self).__init__(*args, **kwargs)
#         self.fields['agence'].queryset = Agences.objects.filter(region_id=10)





        #name = Instances.CharField(widget=forms.TextInput(attrs={'placeholder': 'Name', 'style': 'width: 300px;'}))
        #valide = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder' :'Email', 'style': 'width: 300px;'}))
        # 'placeholder': 'Instance',