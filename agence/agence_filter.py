
import django_filters
from deploiement.models import Agences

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

