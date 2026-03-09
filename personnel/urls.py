
from django.urls import path
from personnel import views

urlpatterns = [
   path('personnel/', views.personnel, name='personnel'),
   path('addPersonnel/', views.addPersonnel, name='addPersonnel'),
   path('modPersonnel/<str:pk>', views.modPersonnel, name='modPersonnel'),
   path('supPersonnel/<str:pk>', views.supPersonnel, name='supPersonnel'),
   path('personnelAgence/<str:pk>', views.personnelAgence, name='personnelAgence'),
   path('addPersonnelAgence/<str:pk>', views.addPersonnelAgence, name='addPersonnelAgence'),
   path('supPersonnelAgence/<str:pk>', views.supPersonnelAgence, name='supPersonnelAgence'),
   path('fonction/', views.fonction, name='fonction'),
   path('addFonction/', views.addFonction, name='addFonction'),
   path('modFonction/<str:pk>', views.modFonction, name='modFonction'),
   path('supFonction/<str:pk>', views.supFonction, name='supFonction'),
   path('statPersonnel/', views.statPersonnel, name='statPersonnel'),

 ]
    # path('tabBordAgence/<str:pk>', views.tabBordAgence, name='tabBordAgence'),
