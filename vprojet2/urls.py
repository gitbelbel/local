"""vprojet2 URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# REST
from rest_framework import routers
from instance.urls import router as instance_router

router  = routers.DefaultRouter()
router.registry.extend(instance_router.registry)


urlpatterns = [
    path('admin/', admin.site.urls, name = 'admin'),
    path('', include('agence.urls') ),   
    path('', include('deploiement.urls') ),     
    path('', include('instance.urls') ),    
    path('', include('equipement.urls') ),    
    path('', include('nd.urls') ),    
    path('', include('accounts.urls') ),
    path('', include('boards.urls')),
    path('', include('personnel.urls')),
    path('', include('testo.urls')),
    path('rest', include(router.urls) ),
    path('api-auth/', include('rest_framework.urls')),
] 
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)  

# +            static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# 
#      + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
#    path('home/', views.home , name='home'),
#