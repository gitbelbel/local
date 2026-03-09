
#(venv) D:\PROJ-PYT\vp30>py manage.py inspectdb 
# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AgenceDeploims(models.Model):
    agence = models.ForeignKey('Agences', models.DO_NOTHING)
    deploiement = models.ForeignKey('Deploiements', models.DO_NOTHING)
    user_id = models.IntegerField(blank=True, null=True)
    date_dep = models.DateField(blank=True, null=True)
    deploye = models.IntegerField()
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'agence_deploims'


class Agences(models.Model):
    codeagence = models.IntegerField(unique=True, blank=True, null=True)
    name = models.CharField(unique=True, max_length=50)
    dossier = models.CharField(max_length=100, blank=True, null=True)
    ip = models.CharField(max_length=15, blank=True, null=True)
    categ = models.ForeignKey('Categs', models.DO_NOTHING)
    etab = models.ForeignKey('Etabs', models.DO_NOTHING)
    region = models.ForeignKey('Regions', models.DO_NOTHING)
    liaison = models.ForeignKey('Liaisons', models.DO_NOTHING)
    pole = models.ForeignKey('Poles', models.DO_NOTHING)
    axe = models.ForeignKey('Axes', models.DO_NOTHING)
    statutagence = models.ForeignKey('Statutagences', models.DO_NOTHING)
    province = models.ForeignKey('Provinces', models.DO_NOTHING)
    groupement = models.ForeignKey('Groupements', models.DO_NOTHING)
    observation = models.CharField(max_length=100, blank=True, null=True)
    avatar = models.CharField(max_length=100, blank=True, null=True)
    daseul = models.IntegerField()
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'agences'


class Articles(models.Model):
    name = models.CharField(unique=True, max_length=100)
    marque = models.CharField(max_length=100)
    modele = models.CharField(max_length=100)
    sfamille = models.ForeignKey('Sfamilles', models.DO_NOTHING)
    ordre = models.IntegerField(blank=True, null=True)
    lienphoto = models.CharField(max_length=100, blank=True, null=True)
    addressable = models.IntegerField(blank=True, null=True)
    modified = models.DateTimeField()
    created = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'articles'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Axes(models.Model):
    name = models.CharField(max_length=30)
    region = models.ForeignKey('Regions', models.DO_NOTHING)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'axes'


class BoardsBoard(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(unique=True, max_length=50)
    description = models.CharField(max_length=150)

    class Meta:
        managed = False
        db_table = 'boards_board'


class BoardsPost(models.Model):
    id = models.BigAutoField(primary_key=True)
    message = models.TextField()
    created_dt = models.DateTimeField()
    created_by = models.ForeignKey(AuthUser, models.DO_NOTHING)
    topic = models.ForeignKey('BoardsTopic', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'boards_post'


class BoardsTopic(models.Model):
    id = models.BigAutoField(primary_key=True)
    subject = models.CharField(max_length=255)
    created_dt = models.DateTimeField()
    board = models.ForeignKey(BoardsBoard, models.DO_NOTHING)
    created_by = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'boards_topic'


class Categs(models.Model):
    name = models.TextField()
    name_abr = models.CharField(max_length=20, blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    lienphoto = models.CharField(max_length=30, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'categs'


class Deploiements(models.Model):
    national = models.IntegerField(blank=True, null=True)
    name = models.CharField(max_length=50)
    num = models.CharField(max_length=20, blank=True, null=True)
    datedep = models.DateField(blank=True, null=True)
    pj = models.CharField(max_length=20, blank=True, null=True)
    nouveaute = models.CharField(max_length=40, blank=True, null=True)
    nb_agence = models.CharField(max_length=5, blank=True, null=True)
    valide = models.IntegerField()
    observation = models.CharField(max_length=20)
    nomexport = models.CharField(max_length=30)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'deploiements'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Equipements(models.Model):
    agence = models.ForeignKey(Agences, models.DO_NOTHING)
    article = models.ForeignKey(Articles, models.DO_NOTHING)
    date_affectation = models.DateTimeField(blank=True, null=True)
    personne = models.CharField(max_length=20, blank=True, null=True)
    cab = models.CharField(max_length=40, blank=True, null=True)
    nserie = models.CharField(max_length=30, blank=True, null=True)
    place_id = models.IntegerField(blank=True, null=True)
    ip = models.CharField(max_length=15, blank=True, null=True)
    panne = models.IntegerField(blank=True, null=True)
    observation = models.CharField(max_length=60, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    createdby_id = models.IntegerField()
    modifiedby_id = models.IntegerField()
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'equipements'


class Etabs(models.Model):
    name = models.CharField(max_length=30)
    name_abr = models.CharField(max_length=10, blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    lienphoto = models.CharField(max_length=30, db_collation='utf8_general_ci', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'etabs'


class Fonctions(models.Model):
    name = models.TextField(blank=True, null=True)
    nameabr = models.TextField(blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.TextField(blank=True, null=True)
    created = models.DateTimeField(blank=True, null=True)
    modified = models.DateTimeField(blank=True, null=True)
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by', blank=True, null=True)
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by', blank=True, null=True)
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'fonctions'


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

    class Meta:
        managed = False
        db_table = 'groupements'


class Instances(models.Model):
    agence = models.ForeignKey(Agences, models.DO_NOTHING)
    name = models.CharField(max_length=100)
    date_instance = models.DateTimeField(blank=True, null=True)
    date_prevue = models.DateTimeField(blank=True, null=True)
    priorite = models.IntegerField()
    valide = models.IntegerField()
    deplace = models.IntegerField(blank=True, null=True)
    date_resolution = models.DateTimeField(blank=True, null=True)
    observation = models.CharField(max_length=100, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    createdby = models.ForeignKey(AuthUser, models.DO_NOTHING)
    modifiedby = models.ForeignKey(AuthUser, models.DO_NOTHING)
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'instances'


class Liaisons(models.Model):
    name = models.CharField(unique=True, max_length=30)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    lienphoto = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)
    name_abr = models.CharField(max_length=20, db_collation='latin1_swedish_ci', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'liaisons'


class Ndlignes(models.Model):
    region = models.CharField(max_length=255, blank=True, null=True)
    agence = models.CharField(max_length=255, blank=True, null=True)
    d = models.CharField(db_column='D', max_length=255, blank=True, null=True)  # Field name made lowercase.
    e = models.CharField(db_column='E', max_length=255, blank=True, null=True)  # Field name made lowercase.
    f = models.CharField(db_column='F', max_length=255, blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(max_length=255, blank=True, null=True)
    h = models.CharField(db_column='H', max_length=255, blank=True, null=True)  # Field name made lowercase.
    i = models.CharField(db_column='I', max_length=255, blank=True, null=True)  # Field name made lowercase.
    j = models.CharField(db_column='J', max_length=255, blank=True, null=True)  # Field name made lowercase.
    k = models.CharField(db_column='K', max_length=255, blank=True, null=True)  # Field name made lowercase.
    l = models.CharField(db_column='L', max_length=255, blank=True, null=True)  # Field name made lowercase.
    m = models.CharField(db_column='M', max_length=255, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ndlignes'


class Nds(models.Model):
    region = models.CharField(max_length=255, blank=True, null=True)
    agence = models.CharField(max_length=255, blank=True, null=True)
    d = models.CharField(db_column='D', max_length=255, blank=True, null=True)  # Field name made lowercase.
    e = models.CharField(db_column='E', max_length=255, blank=True, null=True)  # Field name made lowercase.
    f = models.CharField(db_column='F', max_length=255, blank=True, null=True)  # Field name made lowercase.
    g = models.CharField(db_column='G', max_length=255, blank=True, null=True)  # Field name made lowercase.
    h = models.CharField(db_column='H', max_length=255, blank=True, null=True)  # Field name made lowercase.
    i = models.CharField(db_column='I', max_length=255, blank=True, null=True)  # Field name made lowercase.
    j = models.CharField(db_column='J', max_length=255, blank=True, null=True)  # Field name made lowercase.
    k = models.CharField(db_column='K', max_length=255, blank=True, null=True)  # Field name made lowercase.
    l = models.CharField(db_column='L', max_length=255, blank=True, null=True)  # Field name made lowercase.
    m = models.CharField(db_column='M', max_length=255, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'nds'


class Personnelagences(models.Model):
    agence = models.ForeignKey(Agences, models.DO_NOTHING)
    personnel = models.ForeignKey('Personnels', models.DO_NOTHING)
    created = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified = models.DateTimeField()
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'personnelagences'
        unique_together = (('agence', 'personnel'),)


class Personnels(models.Model):
    name = models.CharField(max_length=30, db_collation='utf8_general_ci')
    namepr = models.CharField(max_length=30, blank=True, null=True)
    sexe = models.CharField(max_length=20, blank=True, null=True)
    region = models.ForeignKey('Regions', models.DO_NOTHING)
    fonction = models.ForeignKey(Fonctions, models.DO_NOTHING, blank=True, null=True)
    affecte = models.IntegerField(blank=True, null=True)
    observation = models.CharField(max_length=50, db_collation='utf8_general_ci', blank=True, null=True)
    created = models.DateTimeField(blank=True, null=True)
    modified = models.DateTimeField(blank=True, null=True)
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by', blank=True, null=True)
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by', blank=True, null=True)
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'personnels'


class Poles(models.Model):
    name = models.CharField(unique=True, max_length=30)
    name_abr = models.CharField(max_length=10, blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=9, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    delted = models.IntegerField()
    lienphoto = models.CharField(max_length=30, db_collation='utf8_general_ci', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'poles'


class Profiles(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=190, blank=True, null=True)
    name2 = models.CharField(max_length=190, blank=True, null=True)
    email = models.CharField(max_length=190, blank=True, null=True)
    phone = models.CharField(max_length=190, blank=True, null=True)
    age = models.CharField(max_length=190, blank=True, null=True)
    avatar = models.CharField(max_length=100, blank=True, null=True)
    created = models.DateTimeField(blank=True, null=True)
    user = models.OneToOneField(AuthUser, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'profiles'


class Provinces(models.Model):
    name = models.CharField(max_length=50)
    name_abr = models.CharField(max_length=10, db_collation='latin1_swedish_ci', blank=True, null=True)
    region = models.ForeignKey('Regions', models.DO_NOTHING)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, db_collation='latin1_swedish_ci', blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    lienphoto = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)
    deleted = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'provinces'


class Rectifs(models.Model):
    name = models.CharField(max_length=100)
    detail = models.CharField(max_length=100, blank=True, null=True)
    applique = models.IntegerField()
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'rectifs'


class Regions(models.Model):
    name = models.CharField(unique=True, max_length=30)
    region = models.IntegerField(blank=True, null=True)
    typeregion_id = models.IntegerField(blank=True, null=True)
    ordre = models.IntegerField(blank=True, null=True)
    ip = models.CharField(max_length=15, blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'regions'


class Sfamilles(models.Model):
    name = models.CharField(unique=True, max_length=100)
    ordre = models.IntegerField(blank=True, null=True)
    typemat = models.ForeignKey('Typemats', models.DO_NOTHING)
    couleur = models.CharField(max_length=9, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'sfamilles'


class Statutagences(models.Model):
    name = models.CharField(unique=True, max_length=30)
    ordre = models.IntegerField(blank=True, null=True)
    couleur = models.CharField(max_length=7, blank=True, null=True)
    deleted = models.IntegerField()
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    lienphoto = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)
    name_abr = models.CharField(max_length=30, db_collation='latin1_swedish_ci', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'statutagences'


class Typemats(models.Model):
    name = models.CharField(unique=True, max_length=30)
    name_abr = models.CharField(max_length=10, blank=True, null=True)
    ordre = models.IntegerField()
    couleur = models.CharField(max_length=7, blank=True, null=True)
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('Users', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    lienphoto = models.CharField(max_length=30, db_collation='utf8_general_ci', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'typemats'


class Users(models.Model):
    region = models.ForeignKey(Regions, models.DO_NOTHING)
    name = models.CharField(max_length=40)
    name_pr = models.CharField(max_length=40, blank=True, null=True)
    username = models.CharField(unique=True, max_length=40)
    password = models.CharField(max_length=40)
    email = models.CharField(max_length=50, blank=True, null=True)
    actif = models.IntegerField()
    created = models.DateTimeField()
    modified = models.DateTimeField()
    created_by = models.ForeignKey('self', models.DO_NOTHING, db_column='created_by')
    modified_by = models.ForeignKey('self', models.DO_NOTHING, db_column='modified_by')
    deleted = models.IntegerField()
    matricule = models.IntegerField(blank=True, null=True)
    fonction = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'

























