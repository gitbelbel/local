from django.db import models
from django.contrib.auth.models import User
from django.db.models import Count, Max, Value
import datetime
from agence.models import Agences


##FONCTIONS
class Fonctions(models.Model):
    name = models.CharField(max_length=50, unique=True)
    nameabr = models.CharField(unique=True, max_length=30)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=50, blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now_add=True)
    deleted = models.IntegerField(default=0)

    def __str__(self):
        return self.name
    
    class Meta:
        managed = False
        db_table = 'fonctions'        

#PERSONNELS
class Personnels(models.Model):
    sexe_type = (
    ('Macsulin', 'Macsulin'),
    ('Feminin', 'Feminin'),
)
    
    name = models.CharField(max_length=50, unique=True)
    namepr = models.CharField(max_length=50, unique=True)
    sexe = models.CharField(default='Macsulin', max_length=20, choices=sexe_type)
    fonction = models.ForeignKey('Fonctions', models.DO_NOTHING, blank=True, null=True)
    affecte = models.IntegerField(blank=True, null=True)
    observation = models.CharField(max_length=50, unique=True)
    observation = models.CharField(max_length=50, db_collation='utf8_general_ci', blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now_add=True)   
    deleted = models.IntegerField(default=0)
    # name = models.CharField(max_length=30, db_collation='utf8_general_ci')
    # namepr = models.CharField(max_length=30, blank=True, null=True)
    def __str__(self):
        return self.name
    
    class Meta:
        managed = False
        db_table = 'personnels'

class Personnelagences(models.Model):
    agence = models.ForeignKey(Agences, on_delete = models.CASCADE, null=False)
    personnel = models.ForeignKey(Personnels, on_delete = models.CASCADE, null=False)
    created = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'personnelagences'
    #     # unique_together = (('agence', 'personnel'),)     

