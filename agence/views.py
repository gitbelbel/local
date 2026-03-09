#from http.client import HTTPResponse
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from agence.agence_form import AgenceForm
from deploiement.models import AgenceDeploims, Instances, Deploiements
from equipement.models import  Articles
from agence.models import  Agences,  Etabs


from .agence_filter import AgenceFilter
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Max, Value

import os
import subprocess
import platform
#####
from agence import agence_module
import agence.requettes as requettes
import requests

### En cours
def encours(request):

        return render(request, 'agence/encours.html')




### Tableau de bord Agences
def tabBordAgence(request):
    # return HttpResponse("TAB Bord")
    # instanceEncours = Instances.objects.all().filter(valide = False).count()
    # deploimEncours = Deploiements.objects.all().filter(valide = False).count()
    # 'instanceEncours': instanceEncours, 'deploimEncours': deploimEncours, 'agenceFerme': agenceFerme, 
    # agenceFerme = Agences.objects.all().filter(statutagence = 3).count()
    ####
    context = {'agenceEtab': requettes.reqAgenceEtab, 'agenceLiaison': requettes.reqAgenceLiaison, 'agenceStatuagence': requettes.reqAgenceStatuagence, 'agenceGroupement': requettes.reqAgenceGroupement, 'agenceAxe': requettes.reqAgenceAxe, 'agenceProvince': requettes.reqAgenceProvince}
    return render(request, 'agence/tabBordAgence.html', context)

### Tableau de bord Equipements
def tabBordEquipement(request):
    # return HttpResponse("TAB Bord")

    ###
    context = {}
    return render(request, 'equipement/tabBordEquipement.html', context)

### Tableau de bord Déploiements
def tabBordDeploiement(request):
    # return HttpResponse("TAB Bord")

    ###
    context = {}
    return render(request, 'deploiement/tabBordDeploiement.html', context)

# DETAIL AGENCE
def albumAgence(request, pk):
    dossierAgence = Agences.objects.get(id=pk).dossier
    agence = Agences.objects.get(id=pk).name
    agence_id = Agences.objects.get(id=pk).id
    cwd = os.getcwd()
    path = "static/dossieragence/" +  dossierAgence 
    dirs = os.listdir( path )
    photos = os.listdir(path)  # Get all the files in that directory
    # print("Files in %r: %s" % (cwd, files))

    context = {'photos': photos, 'dirs': dirs, 'agence_id': agence_id, 'agence': agence, 'dossierAgence': dossierAgence, 'nb_photos': len(photos)}
    return render(request, 'agence/albumAgence.html', context)


# AJOUTER ARTICLE
def addPhotoAgence(request, pk) :
    if request.method == 'POST':
        path = "static/dossieragence/"
        photo = request.FILES['lienphoto']
        # os.rename(path + filename, UPLOAD_FOLDER +'niloofar.jpg') 

    fi = request.FILES['lienphoto']  
    if fi.filename:
        # This code will strip the leading absolute path from your file-name
        fil = os.path.basename(fi.filename)
        # open for reading & writing the file into the server
        open(fi, 'wb').write(fi.file.read())
    return HttpResponse(photo.name)

        # form = ArticleForm(request.POST, files = request.FILES)
        # form = AgenceForm(request.POST)
        
    # form = AgenceForm()
    # context={'form': form}
    return render(request, 'agence/addPhotoAgence.html')        




# def tabBordAgence(pk):
#     return HttpResponse("TAB Bord Agences")


# Create your views here.
def home(request):
    #return HttpResponse("Premier bookstore... HOME......")
    #my_query = request.GET.get('query')
    titre="Agences"
    nb_agence = Agences.objects.filter(region_id=10).count()
    agence = Agences.objects.filter(region_id=10).order_by('name')

    #Filtre
    searchFilter = AgenceFilter(request.GET , queryset=agence)
    nb_agence_etab = Agences.objects.filter(region_id=10).count()
    agence = searchFilter.qs
    nb_agence=agence.count()

    context = {'my_agence': agence, 'nb_agence': nb_agence, 'searchFilter': searchFilter, 'nb_agence_etab': nb_agence_etab, 'titre': titre}    
    return render(request, 'agence/dashboard.html', context)

# DETAIL AGENCE
def detAgence(request, pk):
    my_agence = Agences.objects.get(id=pk)
    context = {'my_agence': my_agence, 'agence_id': pk}
    return render(request, 'agence/detAgence.html', context)

# SUP AGENCE
def delagence(request, pk):
    return HTTPResponse('# SUP AGENCE')

# @login_required(login_url='login')
def etab(request):
    # etab2 = Etabs.objects.all().annotate(nb_agences=Count('agence_id'))['nb_agences']
    etab2 = Etabs.objects.all().order_by('ordre')
    nb_etab = Etabs.objects.all().count
    context = {'myetab2':  etab2, 'nb_etab': nb_etab }
    return render(request, 'agence/etab.html', context)

# @login_required(login_url='login')
def agence(request, pk) :
    my_query = request.GET.get('query')
    etab_x = Etabs.objects.get(id=pk)
    nb_agence = Agences.objects.filter(etab_id=pk, region_id=10).count()
  #  agence = Etabs.Agences-set.all()
    agence = Agences.objects.filter(etab_id=pk, region_id=10)

    #context = {'my_agence': agence,  'my_query': request.GET.get('query')}
    context = {'etab_x': etab_x, 'my_agence': agence, 'nb_agence': nb_agence}
    return render(request, 'agence/agence.html', context)


def agenceTb(request, pk, typeTb) :
    # etab_x = Etabs.objects.get(id=pk)
    # 
    match typeTb:
        case "etab":
            nb_agence = Agences.objects.filter(etab_id=pk, region_id=10).count()
            agence = Agences.objects.filter(etab_id=pk, region_id=10)

        case "liaison":
            nb_agence = Agences.objects.filter(liaison_id=pk, region_id=10).count()
            agence = Agences.objects.filter(liaison_id=pk, region_id=10)

        case "statutagence":
            nb_agence = Agences.objects.filter(statutagence_id=pk, region_id=10).count()
            agence = Agences.objects.filter(statutagence_id=pk, region_id=10)

        case "groupement":
            nb_agence = Agences.objects.filter(groupement_id=pk, region_id=10).count()
            agence = Agences.objects.filter(groupement_id=pk, region_id=10)

        case "province":
            nb_agence = Agences.objects.filter(province_id=pk, region_id=10).count()
            agence = Agences.objects.filter(province_id=pk, region_id=10)

        case "axe":
            nb_agence = Agences.objects.filter(axe_id=pk, region_id=10).count()
            agence = Agences.objects.filter(axe_id=pk, region_id=10)




    context = {'etab_x': typeTb, 'my_agence': agence, 'nb_agence': nb_agence, 'typeTb': typeTb}
    return render(request, 'agence/agenceTb.html', context)


# Ajouter une Agence
# @login_required(login_url='login')
def addagence(request) :
    code_agence_new = Agences.objects.aggregate(codeagence=Max('codeagence'))['codeagence'] + 1

    if request.method == 'POST':
        # form = AgenceForm(request.POST)
        form = AgenceForm(request.POST, request.FILES)  

        if form.is_valid():
            agence = form.save(commit=False)
            agence.codeagence = code_agence_new
            agence.region_id = 10
            agence.save()
            return redirect('/home')
        
        return HttpResponse(form)
    
    form =AgenceForm()
    form = AgenceForm(initial={'codeagence': code_agence_new})
    context={'form': form, 'code_agence_new': code_agence_new}
    return render(request, 'agence/addAgence.html', context)        


# Modifier une Agence
def modagence(request, pk) :
    my_agence = Agences.objects.get(id=pk)
    if request.method == 'POST':
        form = AgenceForm(request.POST, request.FILES, instance=my_agence)
        if form.is_valid():
            # return HttpResponse(form)
            form.save()
            return redirect('/home')
        
    form = AgenceForm(instance = my_agence)
    context={'form': form, 'my_instance': my_agence}
    return render(request, 'agence/modagence.html', context)        








# Test Connexion Agence 
def connexion_agence2222(request, pk):
    ip = Agences.objects.get(id = pk).ip
    print("IP = " + ip)
    # response = ping2(host)
    # response = os.popen('ping ' + ip ).read() 
    # print(res)
    response ="000000000000"

    ###############
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    # command = ['ping', param, '1', ip]
    # response2 = subprocess.run('ping ' +  ip, subprocess.PIPE, capture_output=True, text=True, shell=True)
    response2 = subprocess.run('ping ' +  ip, capture_output=True, text=True)
    # response2 = subprocess.Popen(['echo', 'More output'],  stdout=subprocess.PIPE,   stderr=subprocess.PIPE)

    # response2 =  subprocess.call(command)
    # response2 = "77777"
    context = {'ip': ip, 'response':response, 'response2':response2  }
    # return HttpResponse("Premier bookstore... HOME......ID = " + str(pk)  + "-----IP= " + ip + "----HOST = " + host + " ---RESULT = " + res)
    return render(request, 'agence/connexion_agence.html', context)


def connexion_agence(request, pk):
    ip = Agences.objects.get(id = pk).ip
    # agence = Agences.objects.get(id=pk).name
    agence = agence_module.agenceName(pk)

    ###############
    # proc_stdout = agence_module.ping(ip)
    proc_stdout = agence_module.dir()

    context = {'ip': ip, 'response':proc_stdout, 'agence': agence  }
    return render(request, 'agence/connexion_agence.html', context)


# # DET ARTICLE
# def detarticle(request, pk):
#     return HttpResponse('# DET')



def ping(host):
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', host]

    response =  subprocess.call(command)
    res = os.popen('ping ' + host ).read()
    print ("response = " + str(response) + "------res = " + str(res))
    # and then check the response...
    if response == 0 :
        pingstatus = "DOWN DOWN"
    else:
        pingstatus = "UP UP"
    
    return pingstatus


def ping2(host):
    response = os.popen('ping ' + host ).read()
    print ("RESPONSE = " + str(response) )
    # and then check the response...
    if 'Received = 4' in response  or 'reçus = 4' in response:
        pingstatus = "UP UP"
    else:
        pingstatus = "DOWN DOWN"
    
    return response + " ***************  " + pingstatus




####### tbChartAgence 1 #######
def tbChartAgence(request, type):
    return render(request, 'agence/tbChartAgence.html', {'type': type})

####### tbChartAgence 2 #######
def tbChartAgenceJson(request, type):
    labels = []
    data = []
    ###
    if type =='statutagence':
        reqAgenceEtab = requettes.reqAgenceStatuagence()
    if type=='groupement':
        reqAgenceEtab = requettes.reqAgenceGroupement()
    if type=='liaison':
        reqAgenceEtab = requettes.reqAgenceLiaison()
    if type =='axe':
        reqAgenceEtab = requettes.reqAgenceAxe()
    if type=='province':
        reqAgenceEtab = requettes.reqAgenceProvince()
    if type=='etab':
        reqAgenceEtab = requettes.reqAgenceEtab()



    case_list = []
    for entry in reqAgenceEtab:
        case = {'key1': entry[0], 'key2': entry[1], 'key3':entry[2] }
        case_list.append(case)
    list(case_list)    

    for entry in case_list:
        labels.append(entry['key2'])
        data.append(entry['key3'])
    
    return JsonResponse(data={
        'labels': labels,
        'data': data,
    })



###########################
# coding: utf-8



# age = input("Quel est votre age? : ")
# print("Vous avez %d ans" % age)

# age_plus_un = ajoute_un(age)

# print("Dans un an vous aurez %d ans" % age_plus_un)

# age_plus_deux = ajoute_deux(age)

# print("Dans un an vous aurez %d ans" % age_plus_deux)