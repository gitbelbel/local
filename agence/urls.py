
from django.urls import path
from agence import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('etab/',  views.etab, name='etab'),
    path('agence/<str:pk>', views.agence, name='agence'),
    path('detAgence/<str:pk>', views.detAgence, name='detAgence'),
    path('delagence/<str:pk>', views.delagence, name='delagence'),
    path('addagence/', views.addagence, name='addagence'),
    path('modagence/<str:pk>', views.modagence, name='modagence'),
    path('connexion_agence/<str:pk>', views.connexion_agence, name='connexion_agence'),
    path('tabBordAgence/', views.tabBordAgence, name='tabBordAgence'),
    path('tabBordEquipement/', views.tabBordEquipement, name='tabBordEquipement'),
    path('agenceTb/<str:pk>/<str:typeTb>', views.agenceTb, name='agenceTb'),
    path('tabBordEquipement/', views.tabBordEquipement, name='tabBordEquipement'),
    path('tabBordDeploiement/', views.tabBordDeploiement, name='tabBordDeploiement'),
    path('tbChartAgence/<str:type>', views.tbChartAgence, name='tbChartAgence'),
    path('tbChartAgenceJson/<str:type>', views.tbChartAgenceJson, name='tbChartAgenceJson'),
    path('albumAgence/<str:pk>', views.albumAgence, name='albumAgence'),
    path('addPhotoAgence/<str:pk>', views.addPhotoAgence, name='addPhotoAgence'),
    path('encours/', views.encours, name='encours'),

 ]
    # path('tabBordAgence/<str:pk>', views.tabBordAgence, name='tabBordAgence'),
