from django.db import models
from django.contrib.auth.models import User
from django.db.models import Count, Max, Value
import datetime
from agence.models import Agences

 
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.
class Profiles(models.Model):
    user = models.OneToOneField(User, null=True, on_delete=models.CASCADE, related_name='user_profile')
    name = models.CharField(max_length=190, null=True)
    # name2 = models.CharField(max_length=190, null=True)
    # email = models.CharField(max_length=190, null=True)
    phone = models.CharField(max_length=190, null=True)
    age = models.CharField(max_length=190, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, default="avatars/preson.png")
    created = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        managed = False
        db_table = 'profiles'

# triggred when User object is created
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profiles.objects.create(user=instance)

# Signal
# def create_profile(sender, **kwagrs):
#     if kwagrs['created']:
#         user_profile = Profiles.objects.create( user = kwargs=['instance'] )

# def create_profile(sender, instance, created, **kwargs):
#     if created:
#         Profiles.objects.create(user = instance)
#         print('Profile Created !')

post_save.connect(create_profile, sender = User)


#####################################
#####################################    
 

#####################################
#####################################    

#####################################
#####################################    



# DEPLOIEMENT
class Deploiements(models.Model):
    name = models.CharField(max_length=50)
    datedep = models.DateField(blank=True, null=True)
    nouveaute = models.CharField(max_length=40, blank=True, null=True)
    nb_agence = models.CharField(max_length=5, blank=True, null=True)
    valide = models.IntegerField(default=0)
    created = models.DateTimeField(auto_now=True)
    modified = models.DateTimeField(auto_now=True)    
    #observation = models.CharField(max_length=20)
    #nomexport = models.CharField(max_length=30)
    #num = models.CharField(max_length=20, blank=True, null=True)
    #pj = models.CharField(max_length=20, blank=True, null=True)
    #national = models.IntegerField(blank=True, null=True)
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField(default=0)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.name  
    class Meta:
        managed = False
        db_table = 'deploiements'

#AGENCE-DEPLOIM
class AgenceDeploims(models.Model):
    agence = models.ForeignKey(Agences  , models.DO_NOTHING)
    deploiement = models.ForeignKey('Deploiements', models.DO_NOTHING)
    user_id = models.IntegerField(blank=True, null=True)
    date_dep = models.DateField(blank=True, null=True)
    deploye = models.IntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now_add=True)
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField(default=0)

    def __str__(self):
        return self.agence
    
    class Meta:
        managed = False
        db_table = 'agence_deploims'



        ##########################


#####################################
#####################################    



#####INSTANCE 
class Instances(models.Model):
    agence = models.ForeignKey(Agences, models.DO_NOTHING)
    name = models.CharField(max_length=100)
    date_instance = models.DateTimeField(blank=True, null=True)
    date_prevue = models.DateTimeField(blank=True, null=True)
    priorite = models.IntegerField()
    valide = models.IntegerField(default=0)
    deplace = models.IntegerField(blank=True, null=True)
    date_resolution = models.DateTimeField(blank=True, null=True)        
    observation = models.CharField(max_length=100, blank=True, null=True)
    created = models.DateTimeField(auto_now=True)
    modified = models.DateTimeField(auto_now=True)
    createdby = models.ForeignKey(User, models.DO_NOTHING ,related_name='user_instance_created')
    modifiedby = models.ForeignKey(User, models.DO_NOTHING,related_name='user_instance_modified')
    deleted = models.IntegerField(default=0)

    class Meta:
        managed = False
        db_table = 'instances'


### Recifications
class Rectifs(models.Model):
    name = models.CharField(max_length=100)
    detail = models.TextField(max_length=200)
    applique = models.IntegerField(default=0)
    created = models.DateTimeField(auto_now=True)
    modified = models.DateTimeField(auto_now=True)
    # created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    # modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField(default=0)

    def __str__(self):
        return self.name
    
    class Meta:
        managed = False
        db_table = 'rectifs'         


# Create your models here.
class Customer(models.Model):
    user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=190, null=True)
    name2 = models.CharField(max_length=190, null=True)
    email = models.CharField(max_length=190, null=True)
    phone = models.CharField(max_length=190, null=True)
    age = models.CharField(max_length=190, null=True)
    avatar = models.ImageField(blank=True, null=True, default="preson.png")
    date_created = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.name



          
# # MODELE Users
# class Users(models.Model):
#     ## region = models.ForeignKey('Regions', models.DO_NOTHING)
#     name = models.CharField(max_length=40)
#     name_pr = models.CharField(max_length=40, blank=True, null=True)
#     username = models.CharField(unique=True, max_length=40)
#     password = models.CharField(max_length=40)
#     email = models.CharField(max_length=50, blank=True, null=True)
#     actif = models.IntegerField()
#     created = models.DateTimeField()
#     modified = models.DateTimeField()
#     #created_by = models.ForeignKey(Users, models.DO_NOTHING, db_column='created_by')
#     #modified_by = models.ForeignKey(Users, models.DO_NOTHING, db_column='modified_by')
#     deleted = models.IntegerField()
#     matricule = models.IntegerField(blank=True, null=True)
#     fonction = models.CharField(max_length=50, blank=True, null=True)
#     #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)

#     def __str__(self):
#         return self.name
    
