from typing import Self
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Etabs, Deploiements, Agences, Etabs, Equipements
# from .bookstore_filters import AgenceFilter, TypematFilter
# from .bookstore_form import AgenceForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
 #from deploiement.deploiement_form import DeploiementForm


#DEPLOIEMENT
def deploiement(request):
    nb_deploiement = Deploiements.objects.all().count()
    deploiements = Deploiements.objects.all().order_by('-datedep')

    # Filtre
    # searchFilter = AgenceFilter(request.GET , queryset=agence)
    # nb_agence_etab = Agences.objects.filter(region_id=10).count()
    # agence = searchFilter.qs
    #context = {'my_agence': agence, 'nb_agence': nb_agence, 'searchFilter': searchFilter, 'nb_agence_etab': nb_agence_etab}   
    #  
    context = {'deploiements': deploiements, 'nb_deploiement': nb_deploiement}    
    return render(request, 'deploiement/deploiement.html', context)

# Create your views here.

# # AJOUT DEPLOIEMENT
# def adddeploiement(request):
#     form =DeploiementForm()
#     if request.method == 'POST':
#         form = DeploiementForm(request.POST)
#         context={'form_dep': form}
#     if form.is_valid():
#         form.save()
#         return redirect('/deploiement')
#     context={'form_dep': form}
#     return render(request, 'deploiement/adddeploiement.html', context)        


# # MODIF DEPLOIEMENT
# def moddeploiement(request, pk):
#     my_dep = Deploiements.objects.get(id=pk)
#     form =DeploiementForm(instance=my_dep)
#     if request.method == 'POST':
#         form = DeploiementForm(request.POST, instance=my_dep)
#         #context={'form_dep': form}
#     if form.is_valid():
#         form.save()
#         return redirect('/deploiement')
#     context={'form_dep': form}
#     return render(request, 'deploiement/moddeploiement.html', context)        

# # SUP DEPLOIEMENT
# def deldeploiement(request, pk):
#     my_dep = Deploiements.objects.get(id=pk)
#     if request.method == 'POST':  
#         my_dep.delete()
#         return redirect('/deploiement')

#     context = {'my_dep':my_dep}
#     return render(request, 'deploiement/deldeploiement.html', context)        
