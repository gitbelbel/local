from django import forms
import django_filters
from deploiement import models
from personnel.models import Personnels, Personnelagences, Fonctions
from filtered_form.forms import FilteringForm
from instance.instance_form import InstanceForm


class PersonnelFilter(django_filters.FilterSet): 
    # fonction = django_filters.ModelChoiceFilter(queryset = Fonctions.objects.all().filter('name') )
    # agence = django_filters.ModelChoiceFilter(queryset=Agences.objects.filter(region_id=10).order_by('-name'))

    class Meta:
        model = Personnels
        fields = ['fonction']    
    

