
import django_filters
from equipement.models import   Equipements, Articles
from agence.models import Agences 


from django.forms import ModelForm, TextInput, DateInput, BooleanField, NumberInput, Select, CheckboxInput, FileField

class AgenceFilter(django_filters.FilterSet): 
    class Meta:
        model = Agences
        #fields = '__all__'
        fields = ['etab', 'statutagence',  'axe', 'province']
       # exclude = ['book' , 'status']

class AgenceFilterDeploim(django_filters.FilterSet): 
    class Meta:
        model = Agences
        fields = ['etab']

class TypematFilter(django_filters.FilterSet): 
    # name = Select(label='Hodnocení')
    class Meta:
        model = Equipements
        fields = ['article__sfamille__typemat']
         #fields = '__all__'
     

class ArticleFilter(django_filters.FilterSet): 
    class Meta:
        model = Articles
        fields = ['sfamille__typemat']
         #fields = '__all__'     

class ArticleAgenceFilter(django_filters.FilterSet): 
    class Meta:
        model = Equipements
        fields = ['agence']
         #fields = '__all__'           