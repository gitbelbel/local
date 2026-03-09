#from bookstore import views

from django import urls
from deploiement import views
from django.urls import path

urlpatterns = [
    path('', views.deploiement, name= 'deploiement'),
    path('deploiement/', views.deploiement, name= 'deploiement'),
    path('detDeploiement/<str:pk>', views.detDeploiement, name='detDeploiement'), 
    path('addDeploiement/', views.addDeploiement, name='addDeploiement'),
    path('modDeploiement/<str:pk>', views.modDeploiement, name='modDeploiement'),   
    path('supDeploiement/<str:pk>', views.supDeploiement, name='supDeploiement'), 
    path('agenceconcerne/<str:pk>', views.agenceconcerne, name='agenceconcerne'), 
    path('deployerannuler/<str:pk>', views.deployerannuler, name='deployerannuler'), 
]
#    urls(r'^export/csv/$', views.export_users_csv, name='export_users_csv'),     
#