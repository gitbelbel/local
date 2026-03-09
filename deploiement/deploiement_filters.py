import django_filters
from deploiement.models import Deploiements 
from agence.models import  Agences, Etabs


class DeploiementFilter(django_filters.FilterSet): 
    class Meta:
        model = Deploiements
        fields = '__all__'
        #fields = ['agence']
       # fields = ['book' , 'status']
       # exclude = ['book' , 'status']