import datetime
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from django.contrib import messages
from deploiement.models import AgenceDeploims 
from equipement.models import  Equipements,  Articles, Sfamilles, Typemats
from agence.models import Agences,   Etabs

from .models import *
from .equipement_filter import AgenceFilter, ArticleAgenceFilter, TypematFilter, ArticleFilter
from .equipement_form import ArticleForm, EquipementForm
from django.db.models import Count, Max, Value
import pandas as pd
from django_pandas.io import read_frame
import matplotlib.pyplot as plt
import io
import urllib, base64

###PANDAS
def panda11(request):
    qs = Etabs.objects.all()
    # df = read_frame(qs)
    # df = read_frame(qs, fieldnames=['name', 'couleur', 'name_abr'])
    df = pd.DataFrame(qs)

    df_html = df.to_html()
   
    ############"""
    plt.plot(range(104))
    fig = plt.gcf()
    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    string = base64.b64encode(buf.read())
    uri = urllib.parse.quote(string)


    # df_csv = pd.read_csv('D:/PROJ-PYT/vp10/vprojet2/req_inv_1.txt', sep=';')
    # row_iter = df.iterrows()
    # csv = request.FILES['fileToUpload']
    data = pd.read_csv("D:/PROJ-PYT/vp10/vprojet2/req_inv_1.txt", sep=';')
    print(data)
    df2 = pd.read_csv("D:/PROJ-PYT/vp10/vprojet2/req_inv_1.txt", sep=';',     engine='python', usecols=["name"])
    # df = df.to_json
    df = df.to_json
    # return HttpResponse(df)
    return render(request, 'equipement/panda11.html' , context={"df_html": df_html, "df": df2, 'uri': uri})


# LOGIN
def login_user(request):
    if request.method == 'POST': 
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request , username=username, password=password)

            context = {'username': username, 'password': password, 'user': user}
            #return redirect('about', context)
           
            if user is not None:
                login(request, user)
                return redirect('about')
            else:
                messages.info(request, 'Credentials error')
    
    context = {}
    return render(request, 'equipement/login.html', context)

# LOGOUT
def logout_user(request):  
    logout(request)
    return redirect('login') 


def about(request):
    return render(request, 'equipement/about.html')



# ARTICLES
#@login_required(login_url='login')
def article(request):
    nb_article = Articles.objects.all().count
    my_art = Articles.objects.all().order_by('sfamille__typemat__ordre','sfamille')
    
    #Filtre
    searchFilter = ArticleFilter(request.GET, queryset=my_art)
    my_art = searchFilter.qs
    nb_article = searchFilter.qs.count()
    context = {'my_art':  my_art, 'nb_article': nb_article, 'searchFilter': searchFilter }
    return render(request, 'equipement/article.html', context)


# AJOUTER ARTICLE
def addArticle(request) :
    if request.method == 'POST':
        # form = ArticleForm(request.POST, files = request.FILES)
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/article')
        else:
            return HttpResponse(f"NON VALIDE  {form}")
        
    form = ArticleForm()
    context={'form': form}
    return render(request, 'equipement/addArticle.html', context)        


# MODIFIER ARTICLE
def modArticle222(request,pk): 
    article = Articles.objects.get(id=pk)
    form = ArticleForm(instance = article)
    if request.method == 'POST': 
        form = ArticleForm(request.POST, files = request.FILES, instance = article)
        if form.is_valid():
           form.save()
           return redirect('/article/')

    context={'form': form, 'article': article}
    return render(request, 'equipement/modArticle.html', context)        


# MODIF DEPLOIEMENT
def modArticle(request, pk):
    article = Articles.objects.get(id=pk)
    form =ArticleForm(instance=article)
    if request.method == 'POST':
        # form = ArticleForm(request.POST, instance = article)
        form = ArticleForm(request.POST, request.FILES, instance=article)  
    if form.is_valid():
        form.save()
        return redirect('/article')
    context={'form': form, 'article': article}
    return render(request, 'equipement/modArticle.html', context)        







# SUP PersonnelAgence
def detArticle(request, pk):
    article = Articles.objects.get(id=pk)
    context={'article': article}
    return render(request, 'equipement/detArticle.html', context)        


# SUP PersonnelAgence
def supArticle(request, pk):
    Articles.objects.get(id=pk).delete()
    return redirect('/article/' )


# Article Agences
def articleAgence(request, pk) :
    article = Articles.objects.get(id=pk).name
    lienPhoto = Articles.objects.get(id=pk).lienphoto
    nb_equipement = Equipements.objects.filter(article_id=pk, agence__region_id=10).count()
    equipement = Equipements.objects.filter(article_id=pk, agence__region_id=10).order_by('deleted','agence__name' )

    #Filtre
    searchFilter = ArticleAgenceFilter(request.GET, queryset=equipement)
    equipement = searchFilter.qs
    nb_equipement = equipement.count()
    context = {'lienPhoto': lienPhoto,'article': article,'equipement': equipement,  'nb_equipement': nb_equipement, 'searchFilter': searchFilter}
    return render(request, 'equipement/articleAgence.html', context)


# EQUIPEMENT
def equipement(request, pk) :
    agence_x = Agences.objects.get(id=pk)
    nb_equipement = Equipements.objects.filter(agence_id=pk).count()
    # equipement = Equipements.objects.filter(agence_id=pk).order_by('deleted', 'article', 'article__sfamille__typemat' )
    equipement = Equipements.objects.filter(agence_id=pk).order_by('deleted', 'article__sfamille__typemat__ordre', 'article__sfamille__ordre' )
    #Filtre
    searchFilter2 = TypematFilter(request.GET, queryset=equipement)
    equipement = searchFilter2.qs
    nb_equipement=equipement.count()
    context = {'agence_id': pk ,'agence_x': agence_x, 'equipement': equipement, 'nb_equipement': nb_equipement, 'searchFilter2': searchFilter2}
    return render(request, 'equipement/equipement.html', context)


# EQUIPEMENT SUPPRIMES
def equipementSupprime(request) :
    nb_equipement = Equipements.objects.filter(deleted = 1).count()
    equipement = Equipements.objects.filter(deleted = 1).order_by('article', 'article__sfamille__typemat' )

    #Filtre
    searchFilter2 = TypematFilter(request.GET, queryset=equipement)
    equipement = searchFilter2.qs
    nb_equipement=equipement.count()
    context = {'equipement': equipement, 'nb_equipement': nb_equipement, 'searchFilter2': searchFilter2}
    return render(request, 'equipement/equipementSupprime.html', context)


# DETAIL EQUIPEMENT
def detEquipement(request, pk):
    my_equip = Equipements.objects.get(id=pk)
    context = {'my_equip': my_equip, 'equip_id': pk}

    return render(request, 'equipement/detequipement.html', context)


# AJOUT EQUIPEMENT
def addEquipement(request, pk):
    my_agence = Agences.objects.get(id=pk).name
    # form =EquipementForm(initial={'agence': pk})
    articles = Articles.objects.all().order_by('sfamille__ordre')
    if request.method == 'POST':
        form = EquipementForm(request.POST)
        if form.is_valid():
            equipement = form.save(commit=False)
            equipement.agence_id = pk
            equipement.article_id = request.POST['article']
            equipement.save()
            return redirect('/equipement/'+str(pk))
        else:
            context={'form_equipement': form}
            return render(request, 'equipement/test.html', context)
        
    form = EquipementForm()
    context={'form_equipement': form, 'my_agence': my_agence, 'articles': articles}
    return render(request, 'equipement/addequipement.html', context)


# AJOUT EQUIPEMENT 2
def addEquipement2(request, pk):
    my_agence = Agences.objects.get(id=pk).name
    #form = EquipementForm(initial={'agence': pk})
    form = Equipements()
    articles = Articles.objects.all().order_by('sfamille__ordre')
    if request.method == 'POST':
        postpost = "postpost"
        # form = EquipementForm(request.POST)
        print(request.POST['article_id2'])
        form.agence_id = pk
        form.article_id = request.POST['article_id2']
        form.cab = request.POST['cab']
        form.nserie = request.POST['nserie']
        form.date_affectation = request.POST['date_affectation']
        context={'form_equipement': form, 'postpost': postpost}
        # if form.is_valid():
        form.save()
        return redirect('/equipement/'+str(pk))
        # else:
            # context={'form_equipement': form, 'postpost': postpost}
        # return render(request, 'equipement/test.html', context)
            
    context={'form_equipement': form, 'my_agence': my_agence, 'articles': articles}
    return render(request, 'equipement/addequipement2.html', context)


# TRANSFERT EQUIPEMENT
def transfertEquipement(request, pk):
    equipement = Equipements.objects.get(id=pk)
    agence_id = Equipements.objects.get(id=pk).agence.id
    agence = Agences.objects.get(id=agence_id)
    agences = Agences.objects.all().order_by('name').filter(region_id=10)
    if request.method == 'POST':
        equipement.agence_id = request.POST['agence']
        equipement.save()
        return redirect('/equipement/' + str(request.POST['agence']))
    context={'agences': agences, 'agence': agence}
    return render(request, 'equipement/transfertEquipement.html', context)



#AJAX LIEN PHOTO
def ajaxLienphoto(article_id):
    return True


#AJAX LIEN PHOTO
def photoArticle(request, pk):
   lien1 = Articles.objects.get(id=pk).lienphoto
   return render(request, 'equipement/photoArticle.html', {'article_id': pk, 'lien1': lien1})


# MODIF EQUIPEMENT
def modEquipement(request, pk):
    my_equip = Equipements.objects.get(id=pk)
    agence_id = my_equip.agence.id
    form =EquipementForm(instance=my_equip)
    if request.method == 'POST':
        form = EquipementForm(request.POST, instance=my_equip)
        if form.is_valid():
            form.save()
            return redirect('/equipement/'+str(agence_id))
    context={'form_equipement': form, 'my_equip': my_equip}
    return render(request, 'equipement/modequipement.html', context)        


# SUP EQUIPEMENT
def supEquipement(request, pk):
    my_equip = Equipements.objects.get(id=pk)
    my_equip.deleted = 1
    my_equip.save()
    agence_id = Equipements.objects.get(id=pk).agence.id
    # my_equip.delete()
    return redirect('/equipement/' + str(agence_id))

# SUP EQUIPEMENT DEF
def supEquipementDef(request, pk):
    Equipements.objects.get(id=pk).delete()
    # my_equip.delete()
    return redirect('/equipementSupprime/')





# DET ARTICLE
def detArticle(request, pk):
    return HttpResponse('# DET')

# AJOUT ARTICLE
# def addArticle(request):
#     return HttpResponse('# AJOUT ARTICLE')

# MODIF ARTICLE
def modeArticle(request):
    return HttpResponse('# MODIF ARTICLE')

# SUP ARTICLE
def supArticle(request, pk):
    return HttpResponse('# SUP ARTICLE')




# SUP EQUIPEMENT
# def deldeploiement(request, pk):
#     my_dep = Deploiements.objects.get(id=pk)
#     if request.method == 'POST':  
#         my_dep.delete()
#         return redirect('/deploiement')

#     context = {'my_dep':my_dep}
#     return render(request, 'deploiement/deldeploiement.html', context)        



# def post_edit(request, pk):
#     post = get_object_or_404(Post, pk=pk)
#     if request.method == "POST":
#         form = PostForm(request.POST, instance=post)
#         if form.is_valid():
#             post = form.save(commit=False)
#             post.author = request.user
#             post.published_date = timezone.now()
#             post.save()
#             return redirect('post_detail', pk=post.pk)
#     else:
#         form = PostForm(instance=post)
#     return render(request, 'blog/post_edit.html', {'form': form})







def test(request):

    nb_art = Articles.objects.all().count
    my_art = Articles.objects.all().order_by('sfamille__typemat__ordre','sfamille')
    #Article.objects.values_list('comment_id', flat=True).distinct()

    #agence_source = Agences.objects.values_list('id', flat=True) 
    excludes = ['2', '3']
    liste_exclude = AgenceDeploims.objects.only('id').filter(deploiement_id=103)
    agence_source = Agences.objects.only('id').filter(region_id=10).exclude(id__in = excludes)
    #.exclude(id__in = liste_agence_exclude)

    liste_agence_concerne = AgenceDeploims.objects.all().filter(deploiement_id=103)

    context = {'my_art':  my_art, 'nb_art': nb_art, 'test': 'testooooooo' , 'liste_agence_concerne': liste_agence_concerne, 'agence_source': agence_source, 'liste_exclude': liste_exclude, 'my_art': my_art }
    return render(request, 'equipement/test.html', context) 

