
from django.http.response import HttpResponse
from django.shortcuts import render, redirect
from django.http import HttpResponse
from equipement.equipement_filter import  AgenceFilterDeploim

from .models import  AgenceDeploims, Deploiements, Agences
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from deploiement.deploiement_form import DeploiementForm
from deploiement import deploiement_filters, mesfonction
from django.conf.urls import *
####


#from .models import Agences,  Equipements
#from .bookstore_filters import AgenceFilter, TypematFilter
#from .bookstore_form import AgenceForm
#import deploiement.mesfonction as mesfonction
# from .bookstore_filters import AgenceFilter
#from p1.models
#from .models import Agences


# Create your views here.


# def customer(request):
#     return render(request, 'bookstore/customer.html')

#def user(request):
#    return render(request, 'bookstore/user.html') , *args, **kwargs


#DEPLOIEMENT
def deploiement(request):
    nb_deploiement = Deploiements.objects.filter(valide=False).count()
    deploiements = Deploiements.objects.filter(valide=False).order_by('valide','-datedep')

   # deploiement = Deploiements.objects.get(id=False)
   # deploiements = Deploiements.agence.annotate(nb_agence=Count('agences'))

    if request.method == 'POST':
        type_deploim = request.POST['type_deploim']
        if type_deploim == 'acheve':
            nb_deploiement = Deploiements.objects.filter(valide=1).count()
            deploiements = Deploiements.objects.all().filter(valide=True).order_by('valide','-datedep')


    # Filtre
    # searchFilter = AgenceFilter(request.GET , queryset=agence)
    # nb_agence_etab = Agences.objects.filter(region_id=10).count()
    # agence = searchFilter.qs
    #context = {'my_agence': agence, 'nb_agence': nb_agence, 'searchFilter': searchFilter, 'nb_agence_etab': nb_agence_etab}    
    context = {'deploiements': deploiements, 'nb_deploiement': nb_deploiement}    
    return render(request, 'deploiement/deploiement.html', context)
    #return HttpResponse('hhhhhhhhhhhhhh')

#DET DEPLOIEMENT
def detDeploiement(request, pk):
    return HttpResponse('#DET DEPLOIEMENT')


# AJOUT DEPLOIEMENT
def addDeploiement(request):
    form =DeploiementForm()
    if request.method == 'POST':
        form = DeploiementForm(request.POST)
        context={'form_dep': form}
    if form.is_valid():
        form.save()
        return redirect('/deploiement')
    context={'form': form}
    return render(request, 'deploiement/addDeploiement.html', context)        


# MODIF DEPLOIEMENT
def modDeploiement(request, pk):
    my_dep = Deploiements.objects.get(id=pk)
    form =DeploiementForm(instance=my_dep)
    if request.method == 'POST':
        form = DeploiementForm(request.POST, instance=my_dep)
        #context={'form_dep': form}
    if form.is_valid():
        form.save()
        return redirect('/deploiement')
    context={'form': form}
    return render(request, 'deploiement/modDeploiement.html', context)        

# SUP DEPLOIEMENT
def supDeploiement(request, pk):
    Deploiements.objects.get(id=pk).delete()
    return redirect('/deploiement')
        


# AGENCES CONCERNEES
def agenceconcerne(request, pk):
    my_deploiement = Deploiements.objects.get(id=pk)
    if (request.method == "POST"):
        if request.POST['action'] == 'ajouter' :
            AgenceDeploims(agence_id=request.POST['agence_id'], deploiement_id= pk).save()
        else:   
            agencedeploiement_id = request.POST['agencedeploiement_id']
            AgenceDeploims.objects.get(id=agencedeploiement_id).delete()

        return redirect('/agenceconcerne/' +  str(pk) )
    else:
        #Agence sources 
        select1 = "SELECT agences.id, agences.name , agences.region_id FROM agences WHERE (agences.region_id = '10') AND ( agences.id NOT IN  (SELECT agence_deploims.agence_id FROM agence_deploims WHERE agence_deploims.deploiement_id = " + str(pk) + " )) ORDER BY agences.name "
        agence_non_concerne = AgenceDeploims.objects.raw(select1)
        
        #Filtre
        searchFilter = AgenceFilterDeploim(request.GET, queryset=agence_non_concerne)
        agence_non_concerne = searchFilter.queryset

        #Agence concernees
        select2 = "SELECT agence_deploims.id, agence_deploims.agence_id, agences.name FROM agence_deploims Inner Join agences ON agence_deploims.agence_id = agences.id WHERE agence_deploims.deploiement_id = " + str(pk) + " ORDER BY agences.name "
        agence_concerne = AgenceDeploims.objects.raw(select2)
    
        context = {'agence_concerne': agence_concerne,'agence_non_concerne': agence_non_concerne, 'my_deploiement': my_deploiement, 'deploiement_id':  pk, 'searchFilter': searchFilter}       
        return render(request, 'deploiement/agenceconcerne.html', context)        


# DEPLOYER ANNULER
def deployerannuler(request, pk):
    if (request.method == "POST"):
        action = request.POST['action']
        #deploiement_id = request.POST['deploiement_id'] 
        agencedeploiement_id = request.POST['agencedeploiement_id']
        agencedeploim = AgenceDeploims.objects.get(id = agencedeploiement_id)
        if action == 'annuler':
            agencedeploim.deploye = False
        else:    
            date_dep = request.POST['date_dep']
            agencedeploim.deploye = True
            agencedeploim.date_dep=date_dep

        agencedeploim.save()
        
        return redirect('/deployerannuler/' + str(pk) )
    else:
        my_deploiement = Deploiements.objects.get(id=pk)
        agence_deploye = mesfonction.agencedeploye(pk)
        agence_encours = mesfonction.agenceencours(pk)    
        context = {'agence_deploye': agence_deploye,'agence_encours': agence_encours, 'my_deploiement': my_deploiement}       
        return render(request, 'deploiement/deployerannuler.html', context)             


# # DEPLOYER ANNULER
# def deployerannuler_action(request, pk):
#     return redirect('/deployerannuler/' )


 


# def export_agence_xls(request):
#     response = HttpResponse(content_type='application/ms-excel')
#     response['Content-Disposition'] = 'attachment; filename="users.xls"'

#     wb = xlwt.Workbook(encoding='utf-8')
#     ws = wb.add_sheet('Users')

#     # Sheet header, first row
#     row_num = 0

#     font_style = xlwt.XFStyle()
#     font_style.font.bold = True

#     columns = ['name', 'codeagence', 'ip', ]

#     for col_num in range(len(columns)):
#         ws.write(row_num, col_num, columns[col_num], font_style)

#     # Sheet body, remaining rows
#     font_style = xlwt.XFStyle()

#     rows = Agences.objects.all().values_list('name', 'codeagence', 'ip')
#     for row in rows:
#         row_num += 1
#         for col_num in range(len(row)):
#             ws.write(row_num, col_num, row[col_num], font_style)

#     wb.save(response)
#     return response