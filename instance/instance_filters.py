from django import forms
import django_filters
from deploiement import models
from deploiement.models import Agences, Instances, Rectifs
from filtered_form.forms import FilteringForm
from instance.instance_form import InstanceForm


class InstanceFilter(django_filters.FilterSet): 
    agence = django_filters.ModelChoiceFilter(queryset=Agences.objects.filter(region_id=10), )
    # agence = django_filters.ModelChoiceFilter(queryset=Agences.objects.filter(region_id=10).order_by('-name'))

    class Meta:
        model = Instances
        fields = ['agence']    
    

class RectifFilter(django_filters.FilterSet): 
    # rectif = django_filters.ModelChoiceFilter(queryset=Rectifs.objects.all(), )
    applique = django_filters.filters.BooleanFilter(widget=forms.CheckboxInput)

    class Meta:
        model = Rectifs
        fields = ['applique']  
