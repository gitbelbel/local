from django.db import models
from django.contrib.auth.models import User
from django.db.models import Count, Max, Value
import datetime

from django.db.models.signals import post_save
from django.dispatch import receiver
# Create your models here.

#MODELE ETABS
class Etabs(models.Model):
    name = models.CharField(max_length=30)
    name_abr = models.CharField(max_length=10, blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    lienphoto = models.CharField(max_length=30, db_collation='utf8_general_ci', blank=True, null=True)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

    class Meta:
        managed = False
        db_table = 'etabs'

# MODELE Region
class Regions(models.Model):
    name = models.CharField(unique=True, max_length=30)
    ## region = models.IntegerField(blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    ip = models.CharField(max_length=15, blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
 
    def __str__(self):
        return self.name
    
    class Meta:
        managed = False
        db_table = 'regions'

#MODELE Provinces
class Provinces(models.Model):
    name = models.CharField(max_length=50)
    name_abr = models.CharField(max_length=10, db_collation='latin1_swedish_ci', blank=True, null=True)
    ## region = models.ForeignKey('Regions', models.DO_NOTHING)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, db_collation='latin1_swedish_ci', blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now_add=True)
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField(default=0)
    lienphoto = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
    
    class Meta:
        managed = False
        db_table = 'provinces'         



class Statutagences(models.Model):
    name = models.CharField(unique=True, max_length=30)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    deleted = models.IntegerField(default=0)
    created = models.DateTimeField(auto_now=True)
    modified = models.DateTimeField(auto_now=True)
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    lienphoto = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)
    name_abr = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
    

    def __str__(self):
        return self.name    
    class Meta:
        managed = False
        db_table = 'statutagences'

#MODELE GROUPEMENTS
class Groupements(models.Model):
    name = models.CharField(max_length=30, blank=True, null=True)
    name_abr = models.CharField(max_length=10, db_collation='latin1_swedish_ci', blank=True, null=True)
    region = models.ForeignKey('Regions', models.DO_NOTHING)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, db_collation='latin1_swedish_ci')
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.IntegerField()
    modified_by = models.IntegerField()
    lienphoto = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
    

    def __str__(self):
        return self.name 

    class Meta:
        managed = False
        db_table = 'groupements'

#MODELE AXES
class Axes(models.Model):
    name = models.CharField(max_length=30)
    region = models.ForeignKey('Regions', models.DO_NOTHING)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
    

    def __str__(self):
        return self.name  

    class Meta:
        managed = False
        db_table = 'axes'      

#MODELE CATEG
class Categs(models.Model):
    name = models.TextField()
    name_abr = models.CharField(max_length=20, blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    lienphoto = models.CharField(max_length=30, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)


    def __str__(self):
        return self.name  

    class Meta:
        managed = False
        db_table = 'categs'          

#MODELE POLES
class Poles(models.Model):
    name = models.CharField(unique=True, max_length=30)
    name_abr = models.CharField(max_length=10, blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=9, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    delted = models.IntegerField()
    lienphoto = models.CharField(max_length=30, db_collation='utf8_general_ci', blank=True, null=True)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.name  

    class Meta:
        managed = False
        db_table = 'poles'        

#MODEL Agences
class Agences(models.Model):
    codeagence = models.IntegerField(unique=True, blank=True, null=True)
    name = models.CharField(unique=True, max_length=30)
    ip = models.CharField(max_length=15, blank=True, null=True)
    dossier = models.CharField(unique=True, max_length=100)

    categ = models.ForeignKey('Categs', models.DO_NOTHING)
    etab =   models.ForeignKey('Etabs',   models.DO_NOTHING)
    region = models.ForeignKey('Regions', models.DO_NOTHING)
    # liaison = models.ForeignKey('Liaisons', models.DO_NOTHING)
    pole = models.ForeignKey('Poles', models.DO_NOTHING, null=True, default=1)
    axe = models.ForeignKey('Axes', models.DO_NOTHING)
    statutagence = models.ForeignKey('Statutagences', models.DO_NOTHING)
    province = models.ForeignKey('Provinces', models.DO_NOTHING)
    groupement = models.ForeignKey('Groupements', models.DO_NOTHING)

    observation = models.CharField(max_length=50, blank=True, null=True, default='ras')
    daseul = models.IntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now_add=True)
    #date_created = models.DateTimeField(auto_now_add=True, null=True)
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField(default=0)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, default="avatars/preson.png")

    def __str__(self):
        return self.name

    class Meta:
        managed = False
        db_table = 'agences'
        ordering = ['region', 'name']


#LIAISONS
class Liaisons(models.Model):
    name = models.CharField(unique=True, max_length=30)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    created = models.DateTimeField()
    #modified = models.DateTimeField()
    # created_by = models.ForeignKey('User', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    lienphoto = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)
    name_abr = models.CharField(max_length=20, db_collation='latin1_swedish_ci', blank=True, null=True)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
    agence = models.ManyToManyField(Agences, through='agenceliaisons')
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

    class Meta:
        managed = False
        db_table = 'liaisons'        

#Agence Liaisons        
class AgenceLiaisons(models.Model):
    agence = models.ForeignKey(Agences, null=True, on_delete=models.CASCADE)
    liaison = models.ForeignKey(Liaisons, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.agence.name + '-->' + self.liaison.name

    class Meta:
        managed = False
        db_table = 'agenceliaisons'        