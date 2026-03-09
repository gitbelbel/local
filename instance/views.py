from django.shortcuts import render, HttpResponse, redirect
from .instance_form import InstanceForm, RectifForm
from deploiement.models import Instances , Rectifs
from .instance_filters import InstanceFilter, RectifFilter
from django.core.paginator import Paginator

from rest_framework import viewsets
from equipement.serializers import InstanceSerializer

# Create your views here.
def instance(request) :
    nb_instance = Instances.objects.count()
  #  agence = Etabs.Agences-set.all()
    instance = Instances.objects.filter(agence__region=10).order_by('-date_instance','agence')

    #Filtre
    searchFilter = InstanceFilter(request.GET, queryset=instance)
    instance = searchFilter.qs
    nb_instance=instance.count()
    context = {'nb_instance': nb_instance, 'instance': instance, 'searchFilter': searchFilter}
    return render(request, 'instance/instance.html', context)


#DET INSTANCE
def detInstance(request, pk):
    return HttpResponse(' # DET INSTANCE')

# Create your views here.
def instance_pagination(request) :
    nb_instance = Instances.objects.count()
  #  agence = Etabs.Agences-set.all()
    instance = Instances.objects.all().order_by('-date_instance','agence')
    
    #Filtre
    searchFilter = InstanceFilter(request.GET, queryset=instance)
    instance = searchFilter.qs
    #Pagination
    paginator = Paginator(instance, 10) # Show 25 contacts per page.
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)


    context = {'nb_instance': nb_instance, 'instance': instance, 'searchFilter': searchFilter, 'page_obj': page_obj}
    return render(request, 'instance/instance.html', context)


# Ajouter une Instance
def addInstance(request) :
    if request.method == 'POST':
        form = InstanceForm(request.POST)
        if form.is_valid():
            my_instance = form.save(commit=False)
            my_instance.createdby = request.user
            my_instance.modifiedby = request.user

            my_instance.save()
            return redirect('/instance')
    
    form =InstanceForm()
    context={'form': form}
    return render(request, 'instance/addInstance.html', context)        


# Modifier une Instance
def modInstance(request,pk): 
    my_instance = Instances.objects.get(id=pk)
    if request.method == 'POST': 
       form = InstanceForm(request.POST, instance=my_instance)
       if form.is_valid():
           form.save()
           return redirect('/instance')
       
    form = InstanceForm(instance=my_instance)
    context={'form': form, 'my_instance': my_instance}
    return render(request, 'instance/modInstance.html', context)        


# SUP INSTANCE
def supInstance(request, pk):
    Instances.objects.get(id=pk).delete()
    return redirect('/instance')
       

# REST DJANGO

class InstanceViewSet(viewsets.ModelViewSet):

    queryset = Instances.objects.all().filter(id__lt =   200)
    serializer_class = InstanceSerializer
    filterset_fields = ['name']
    search_fields = ['name']



# Rectif
def rectif(request) :
    nb_rectif = Rectifs.objects.count()
    rectif = Rectifs.objects.all()   
    # rectif = Rectifs.objects.filter(agence__region=10).order_by('agence', '-date_instance')


    #Filtre
    searchFilter = RectifFilter(request.GET , queryset=rectif)
    # nb_rectif = Rectifs.objects.all().count()
    rectif = searchFilter.qs
    nb_rectif = rectif.count()

    #Filtre
    context = {'nb_rectif': nb_rectif, 'rectif': rectif, 'searchFilter': searchFilter}
    return render(request, 'instance/rectif.html', context)



# Ajouter une Rectif
def addRectif(request) :
    if request.method == 'POST':
        # return HttpResponse( f"Applique =====   {request.POST.getlist('applique2') }"  )
        # return HttpResponse(request.POST.getlist('applique2') )

        form = RectifForm(request.POST)
        if form.is_valid():
            rectif = form.save(commit=False)
            if (request.POST['applique2'] == '0'):
                rectif.applique = 1
            else:    
                rectif.applique = 0
            rectif.save()            
            #form.save()
            return redirect('/rectif')
        return HttpResponse(form)
    

    form = RectifForm()
    context={'form': form, 'tags': {'AAA': 'aaa', 'BBB': 'bbbb' , 'BBB': 'ccc'} }
    return render(request, 'instance/addRectif.html', context)        


# Modifier une Rectif
def modRectif(request,pk): 
    my_rectif = Rectifs.objects.get(id=pk)
    if request.method == 'POST': 
       form = RectifForm(request.POST, instance=my_rectif)
       if form.is_valid():
            rectif = form.save(commit=False)
            rectif.applique = 1
            rectif.save()             
            # form.save()
            return redirect('/rectif')
       
    form = RectifForm(instance=my_rectif)
    context={'form': form, 'my_rectif': my_rectif}
    return render(request, 'instance/modRectif.html', context)        



# SUP INSTANCE
def supRectif(request, pk):
    # return HttpResponse('# SUP INSTANCE ')
    Rectifs.objects.get(id=pk).delete()
    return redirect("/rectif")
    