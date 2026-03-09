
from django.urls import path
#from unicodedata import name

from equipement import views
from django.contrib import admin

urlpatterns = [
    path('equipement/<str:pk>', views.equipement, name='equipement'),
    path('equipementSupprime/', views.equipementSupprime, name='equipementSupprime'),
    path('about/', views.about, name='about'),
    path('article/', views.article, name='article'),
    path('addArticle/', views.addArticle, name='addArticle'),
    path('modArticle/<str:pk>', views.modArticle, name='modArticle'),
    path('detArticle/<str:pk>', views.detArticle, name='detArticle'),
    path('supArticle/<str:pk>', views.supArticle, name='supArticle'),
    path('articleAgence/<str:pk>', views.articleAgence, name='articleAgence'),
    path('addEquipement/<str:pk>', views.addEquipement, name='addEquipement'),
    path('addEquipement2/<str:pk>', views.addEquipement2, name='addEquipement2'),
    path('modEquipement/<str:pk>', views.modEquipement, name='modEquipement'),
    path('detEquipement/<str:pk>', views.detEquipement, name='detEquipement'),
    path('supEquipement/<str:pk>', views.supEquipement, name='supEquipement'),
    path('supEquipementDef/<str:pk>', views.supEquipementDef, name='supEquipementDef'),
    path('transfertEquipement/<str:pk>', views.transfertEquipement, name='transfertEquipement'),
    path('photoArticle/<str:pk>', views.photoArticle, name='photoArticle'),
    path('test/', views.test, name='test'),
    path('panda11/', views.panda11, name='panda11'),

 ]

# urlpatterns = [
#     path('home/', views.home, name='home'),
#     path('etab/',  views.etab, name='etab'),
#     path('agence/<str:pk>', views.agence, name='agence'),
#     path('detagence/<str:pk>', views.detagence, name='detagence'),
#     path('delagence/<str:pk>', views.delagence, name='delagence'),
#     path('addagence/', views.addagence, name='addagence'),
#     path('modagence/<str:pk>', views.modagence, name='modagence'),
#     path('equipement/<str:pk>', views.equipement, name='equipement'),
#     path('about/', views.about, name='about'),
#     path('article/', views.article, name='article'),
#     path('addarticle/', views.addarticle, name='addarticle'),
#     path('modarticle/<str:pk>', views.modarticle, name='modarticle'),
#     path('detarticle/<str:pk>', views.detarticle, name='detarticle'),
#     path('delarticle/<str:pk>', views.delarticle, name='delarticle'),
#     path('addequipement/<str:pk>', views.addequipement, name='addequipement'),
#     path('addequipement2/<str:pk>', views.addequipement2, name='addequipement2'),
#     path('modequipement/<str:pk>', views.modequipement, name='modequipement'),
#     path('detequipement/<str:pk>', views.detequipement, name='detequipement'),
#     path('test/', views.test, name='test'),
#     path('supequipement/<str:pk>', views.detequipement, name='supequipement'),
#     path('photoarticle/<str:pk>', views.photoarticle, name='photoarticle'),
#  ]



    # path('login/', views.login, name='login'),
    # path('logout/', views.logout_user, name='logout'),