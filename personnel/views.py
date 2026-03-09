from django.shortcuts import redirect, render
from pyparsing import Iterable
from agence.agence_form import AgenceForm
from personnel.models import Agences, Personnels, Fonctions, Personnelagences
from personnel.personnel_form import PersonnelAgenceForm, PersonnelForm, FonctionForm
from personnel.personnel_filters import PersonnelFilter
from django.http.response import HttpResponse
import matplotlib.pyplot as plt
import numpy as np
import urllib, base64
import io
from django.db.models import Count, Max, Value
import agence.requettes as requettes
from django.db import connection
import numpy as np
import pandas as pd
# Create your views here.

def reqAgenceEtab222():
    req =   "SELECT   etabs.name as etab, Count(agences.id) as nbAgence FROM  agences Inner Join etabs ON etabs.id = agences.etab_id " +  " WHERE agences.region_id =  '10' GROUP BY agences.etab_id,etabs.name  ORDER BY  etabs.ordre ASC"
    #    req =   "SELECT etabs.name as etab, Count(agences.id) as nbAgence FROM  agences Inner Join etabs ON etabs.id = agences.etab_id " +  " WHERE agences.region_id =  '10' GROUP BY agences.etab_id,etabs.name  ORDER BY  etabs.ordre ASC"

    with connection.cursor() as cursor:
        abc = cursor.execute(req) 
        query = dict(cursor.fetchall())
    return query



 ### Tableau de bord Agences
def tabBordAgence(request):
    # context = {'agenceEtab': requettes.reqAgenceEtab, 'agenceLiaison': requettes.reqAgenceLiaison, 'agenceStatuagence': requettes.reqAgenceStatuagence, 'agenceGroupement': requettes.reqAgenceGroupement, 'agenceAxe': requettes.reqAgenceAxe, 'agenceProvince': requettes.reqAgenceProvince}
    context = {'agenceEtab': requettes.reqAgenceEtab}
    return render(request, 'agence/tabBordAgence.html', context)



###STAT
def statPersonnel(request):
    queryset = (Personnels.objects.values('fonction__name').annotate(nb_fonction=Count('name')) )
    queryset_agence = (Agences.objects.values('etab__name').annotate(nb_agence=Count('id')).filter(region_id=10) )
    # queryset = (Personnels.objects.values('is_active',).filter(is_staff=True,).annotate(total=Count('id'),).order_by('is_staff','total',))

    # pers = Personnels.objects.values_list('id','name','fonction__name')
    pers = Personnels.objects.values_list('id', 'fonction_id' )
    tab1 = []
    tab2 = []
    tab3 = []

    for item in queryset_agence:
        tab1.append(item['etab__name'])
        tab2.append(item['nb_agence'])
        tab3.append(item )
    # data = [70,20,10,50]
    # labels = ['Python', 'Javascript', 'HTML', 'Java']
    # explode = [0.1,0,0.2,0]

    # plt.pie(tab2, labels=tab1   ,shadow=True, startangle=80,autopct="%1.2f%%", wedgeprops = {'edgecolor': 'black'})
    # plt.pie(tab2, labels=tab1  ,shadow=True, startangle=80, autopct="%1.2f%%", wedgeprops = {'edgecolor': 'black'})
    # plt.pie(tab2, labels=tab1 , autopct="%1.2f%%")
    plt.bar(tab1, tab2, width=0.25, label = 'Statistiques des collaborateur', color = ['orange', 'blue', 'green', 'red'] )
    # plt.xticks(tab2, tab1, rotation=90)

    # plt.show()
 
    #################################
    plt.title('Statistiques des collaborateur')
    plt.xlabel('Etablissements')
    plt.ylabel('Nb')
    #################################
    fig = plt.gcf()
    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    string = base64.b64encode(buf.read())
    uri = urllib.parse.quote(string)
    context = {'data':  uri ,   'queryset': queryset, 'tab1': tab1, 'tab2': tab2, 'tab3': tab3}

    # context = {'data':  uri , 'agenceEtab': agenceEtab, 'abc': queryset}
    return render(request, 'personnel/statPersonnel.html', context)





###STAT
def statPersonnel222(request):
    # %matplotlib inline
    plt.style.use('seaborn')
    dev_x = [25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
    dev_y = [38496, 42000, 46752, 49320, 53200,
            56000, 62316, 64928, 67317, 68748, 73752]



    plt.title('Salary for each age')
    plt.xlabel('Age')
    plt.ylabel('Salary')

    plt.plot(dev_x, dev_y, color='r', linestyle='--', marker='o', label = 'Mean Dev Salary')
    # plt.show()
    fig = plt.gcf()
    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    string = base64.b64encode(buf.read())
    uri = urllib.parse.quote(string)

    context = {'data':  uri }
    return render(request, 'personnel/statPersonnel.html', context)





### En cours
def personnel222   (request):
    personnel = Personnelagences.objects.all().order_by('agence__name', 'personnel__fonction__ordre', 'personnel__name')
    # equipement = Equipements.objects.filter(agence_id=pk).order_by('article', 'article__sfamille__typemat' )
    # personnel = Personnelagences.objects.all().order_by('agence__name')

    # nb_etab = Etabs.objects.all().count
    context = {'personnel':  personnel }
    return render(request, 'personnel/personnelAgence.html', context)




### PersonnelAgence
def personnelAgence(request, pk):
    agence = Agences.objects.get(id=pk)
    personnel = Personnelagences.objects.all().order_by('agence__name', 'personnel__fonction__ordre', 'personnel__name').filter(agence__id=pk)
    context = {'personnel':  personnel, 'agence_id': pk ,'agence': agence }
    return render(request, 'personnel/personnelAgence.html', context)

### Ajout PersonnelAgence
def addPersonnelAgence(request, pk):
    if request.method == 'POST':
        form = PersonnelAgenceForm(request.POST)

        if form.is_valid():
            agence = form.save(commit=False)
            agence.agence_id = pk
            agence.save()
            return redirect('/personnelAgence/'+ str(pk) )
    
    form = PersonnelAgenceForm()
    # form = PersonnelAgenceForm(initial={'codeagence': code_agence_new})
    context={'form': form}
    return render(request, 'personnel/addPersonnelAgence.html', context)


# SUP PersonnelAgence
def supPersonnelAgence(request, pk):
    pa = Personnelagences.objects.get(id=pk)
    agnce_id = Personnelagences.objects.get(id=pk).agence.id
    pa.delete()
    return redirect('/personnelAgence/'+ str(agnce_id ) )

def encours():
    pass



### Personnel
def personnel  (request):
    # personnel = Personnels.objects.all().order_by('agence__name', 'personnel__fonction__ordre', 'personnel__name')
    personnelCount = Personnels.objects.all().count()
    personnel = Personnels.objects.all().order_by('fonction__name', 'name')

    ##Filter
    searchFilter = PersonnelFilter(request.GET, queryset = personnel)
    personnel = searchFilter.qs
    personnelCount = personnel.count()

    context = {'personnel':  personnel , 'personnelCount':  personnelCount, 'searchFilter':  searchFilter}
    return render(request, 'personnel/personnel.html', context)




### Ajout Personne
def addPersonnel(request):
    if request.method == 'POST':
        form = PersonnelForm(request.POST)

        if form.is_valid():
            personnel = form.save(commit=False)
            personnel.region_id = 10
            personnel.save()
            return redirect('/personnel')
    
    form = PersonnelForm()
    context={'form': form}
    return render(request, 'personnel/addPersonnel.html', context)

### Modif personnel
def modPersonnel(request, pk):
    personne = Personnels.objects.get(id=pk)
    form = PersonnelForm(instance = personne)

    if request.method == 'POST':
        form = PersonnelForm(request.POST)
        form = PersonnelForm(request.POST, instance=personne)

        if form.is_valid():
            form.save()
            return redirect('/personnel')
    
    # form = PersonnelForm()
    context={'form': form}
    return render(request, 'personnel/addPersonnel.html', context)



### Sup personnel
def supPersonnel(request, pk):
    Personnels.objects.get(id=pk).delete()
    return redirect('/personnel/' )


### fonction
def fonction  (request):
    fonctionCount = Fonctions.objects.all().count()
    fonction = Fonctions.objects.all().order_by('name')
    context = {'fonction':  fonction , 'fonctionCount':  fonctionCount }
    return render(request, 'personnel/fonction.html', context)


### Ajout fonction
def addFonction(request):
    if request.method == 'POST':
        form = FonctionForm(request.POST)

        if form.is_valid():
            fonction = form.save(commit=False)
            # personnel.region_id = 10
            fonction.save()
            return redirect('/fonction')
    
    form = FonctionForm()
    context={'form': form}
    return render(request, 'personnel/addFonction.html', context)


### Modif fonction
def modFonction(request, pk):
    fonction = Fonctions.objects.get(id=pk)
    form = FonctionForm(instance = fonction)

    if request.method == 'POST':
        # form = FonctionForm(request.POST)
        form = FonctionForm(request.POST, instance=fonction)

        if form.is_valid():
            form.save()
            return redirect('/fonction')
    
    context={'form': form}
    return render(request, 'personnel/addFonction.html', context)


### Sup fonction
def supFonction(request, pk):
    Fonctions.objects.get(id=pk).delete()
    return redirect('/fonction/' )





###STAT
def statPersonnel55555(request):
    agenceEtab  = reqAgenceEtab222
    result =  agenceEtab
    # return HttpResponse(agenceEtab)

    # split dictionary into keys and values
    # keys = list(result.keys())
    # values =list(result.values())

    # for first, second in agenceEtab:
    #     print(first, second)
    # abc = ((1, 'Agence', 99), (2, 'Guichet annexe', 12), (12, 'Barid cash', 32), (5, 'DR', 20), (9, 'Agences postales', 7), (13, 'Mobile', 4))

    # labels = []
    # data = []
    # case_list = []
    # for entry in agenceEtab:
    #     case = {'key1': entry[0], 'key2': entry[1], 'key3':entry[2] }
    #     case_list.append(case)
    # list(case_list) 

    # for index, tup in enumerate(agenceEtab):
    #     print(index)
    #     print(tup[0])
    #     print(tup[1])

    # for tup in agenceEtab:
    #     for item in tup:
    #         print(item)
    # return HttpResponse(agenceEtab)

    ##
    # %matplotlib inline
    # plt.style.use('seaborn')
    dev_x = [25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
    dev_y = [38496, 42000, 46752, 49320, 53200,
            56000, 62316, 64928, 67317, 68748, 73752]

    plt.title('Salary for each age')
    plt.xlabel('Age')
    plt.ylabel('Salary')

    # plt.plot(dev_x, dev_y, color='r', linestyle='--', marker='o', label = 'Mean Dev Salary')
    # plt.plot(keys, values, color='b' , marker='o', label = 'Mean Dev Salary')
    plt.pie(float(agenceEtab), shadow=True, startangle=80,autopct="%1.2f%%", wedgeprops = {'edgecolor': 'black'})
    # plt.pie(data, labels=labels,shadow=True, startangle=80,autopct="%1.2f%%", wedgeprops = {'edgecolor': 'black'})


    plt.show()
    fig = plt.gcf()
    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    string = base64.b64encode(buf.read())
    uri = urllib.parse.quote(string)

    context = {'data':  uri , 'agenceEtab': agenceEtab, 'abc': type(result) }
    return render(request, 'personnel/statPersonnel.html', context)



###########
def pivotPersonnel(request):
    sample = pd.read_excel(r'D:\PROJ-PYT\vp20\DOC\req_inv_1.xls')
    sample.head()
    pd.pivot_table(data=sample,  index=['typemat', 'sfamille'], values=['agence'])
    pass