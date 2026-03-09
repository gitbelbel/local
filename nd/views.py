from django.shortcuts import render
#from django.http import HttpResponse
# Create your views here.


def nd(request):
    #return HttpResponse('DNDNDNDNDNDNDN')
    return render(request, 'nd/nd.html')
