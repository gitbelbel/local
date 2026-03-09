from django.db import models
from django.db import models
from django.contrib.auth.models import User
from django.db.models import Count, Max, Value
import datetime

from agence.models import Agences
# Create your models here.



### TYPEMATS
class Typemats(models.Model):
    name = models.CharField(unique=True, max_length=30)
    name_abr = models.CharField(max_length=10, blank=True, null=True)
    ordre = models.IntegerField()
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
        db_table = 'typemats'

### SFAMILLES
class Sfamilles(models.Model):
    name = models.CharField(unique=True, max_length=100)
    ordre = models.IntegerField(blank=True, null=True)
    typemat = models.ForeignKey('Typemats', models.DO_NOTHING)
    couleur = models.CharField(max_length=9, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField(blank=True, null=True)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

    class Meta:
        managed = False
        db_table = 'sfamilles'

### ARTICLES
class Articles(models.Model):
    name = models.CharField(unique=True, max_length=30)
    marque = models.CharField(max_length=50)
    modele = models.CharField(max_length=50)
    sfamille = models.ForeignKey('Sfamilles', models.DO_NOTHING)
    ordre = models.IntegerField(blank=True, null=True)
    #lienphoto = models.FileField(upload_to='.', max_length=60)
    created = models.DateField(auto_now_add=True)
    modified = models.DateField(auto_now_add=True) 
    deleted = models.IntegerField(default=0)
    # lienphoto = models.FileField(upload_to='uploads/%Y/%m/%d/')
    # lienphoto = models.FileField(upload_to='photo_materiel/')
    lienphoto = models.ImageField(upload_to='photo_materiel/', blank=True, null=True, default="photo_materiel/abeille.gif")

    ##created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    #photo = models.ImageField(upload_to='cars')
    #specs = models.FileField(upload_to='specs')

    def __str__(self):
        return self.name

    class Meta:
        managed = False
        db_table = 'articles'
        ordering = ['name']

### EQUIPEMENTS
class Equipements(models.Model):
    agence = models.ForeignKey(Agences, models.DO_NOTHING)
    article = models.ForeignKey(Articles, models.DO_NOTHING)
    date_affectation = models.DateTimeField()
    personne = models.CharField(max_length=20, blank=True, null=True)
    cab = models.CharField(max_length=40, blank=True, null=True)
    nserie = models.CharField(max_length=30, blank=True, null=True)
    #place_id = models.IntegerField(blank=True, null=True)
    ip = models.CharField(max_length=15, blank=True, null=True)
    panne = models.IntegerField(blank=True, null=True)
    observation = models.CharField(max_length=60, blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now_add=True)
    #created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    #modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField(default=0)
    #user = models.OneToOneField(User,null=True, on_delete=models.CASCADE)
    # createdby = models.ForeignKey('AuthUser',related_name='user_equip_created', on_delete=models.CASCADE)
    # modifiedby = models.ForeignKey('AuthUser',related_name='user_equip_modified', on_delete=models.CASCADE)

    def __str__(self):
        return self.article

    class Meta:
        managed = False
        db_table = 'equipements'


