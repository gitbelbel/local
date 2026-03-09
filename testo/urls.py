
from django.urls import path
from testo import views

urlpatterns = [
   path('testChart/', views.testChart, name='testChart'),
   path('pie_chart/', views.pie_chart, name='pie_chart'),   
   path('population-chart/', views.population_chart, name='population-chart'),
   path('home2', views.home2, name='home2'),
   path('panda1', views.panda1, name='panda1'),
   path('scannetwork', views.scannetwork, name='scannetwork'),
   path('album1', views.album1, name='album1'),

 ]
    # path('tabBordAgence/<str:pk>', views.tabBordAgence, name='tabBordAgence'),
