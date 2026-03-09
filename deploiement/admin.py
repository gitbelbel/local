from django.contrib import admin

from personnel.models import Fonctions, Personnelagences, Personnels

# Register your models here.
# from .models import Customer, Deploiements, Etabs, Agences , Equipements, Articles, Sfamilles, Instances , Regions ,  Poles, AgenceDeploims, Statutagences, Bord, Topic, Post
from .models import *
from boards.models import *
from agence.models import *
from equipement.models import *

class EtabAdmin(admin.ModelAdmin):
    fields = ('name', 'ordre', 'couleur')
    list_display = ('name', 'ip', 'couleur')

# Register your models here.
admin.site.register(Customer)
admin.site.register(Profiles)
admin.site.register(Deploiements)
admin.site.register(Etabs)
admin.site.register(Agences)
admin.site.register(Equipements)
admin.site.register(Sfamilles)
admin.site.register(Instances)
admin.site.register(Regions)
admin.site.register(Poles)
admin.site.register(AgenceDeploims)
admin.site.register(Articles)
admin.site.register(Statutagences)
admin.site.register(Personnels)
admin.site.register(Fonctions)
admin.site.register(Personnelagences)
admin.site.register(AgenceLiaisons)
admin.site.register(Board)
admin.site.register(Topic)
admin.site.register(Post)
admin.site.register(Liaisons)

# admin.site.register(Etabs, EtabAdmin)
