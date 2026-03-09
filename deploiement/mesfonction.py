
from deploiement.models import Agences, AgenceDeploims, Deploiements


def agenceconcerne2(id):
    return "AGENCES CONCERNEESSSSSSS" 

# AGENCES CONCERNEES
def agencenonconcerne(pk):
    return AgenceDeploims.objects.filter(deploiement_id=pk)   

# AGENCES NON CONCERNEES
def agenceconcerne(pk):
    return AgenceDeploims.objects.filter(deploiement_id=pk)   

# AGENCES DEPLOYEES
def agencedeploye(pk):
    return AgenceDeploims.objects.filter(deploiement_id=pk, deploye=True).order_by('agence__name') 

# AGENCES EN COURS
def agenceencours(pk):
    return AgenceDeploims.objects.filter(deploiement_id=pk, deploye=False).order_by('agence__name')     

# ANNULER AGENCE DEPLOYE
def annulerdeployeragence(agencedeploiement_id):
    print("VAAAAAAAA" + str(agencedeploiement_id) )

    agencedeploim = AgenceDeploims.objects.get('agencedeploiement_id')
    agencedeploim.deploye = False
    agencedeploim.save()
    return True



# AJOUTER AGENCE  DEPLOYEE
def deployeragence(agencedeploiement_id):
    agencedeploim = AgenceDeploims.objects.get('agencedeploiement_id')
    agencedeploim.deploye = True
    agencedeploim.save()
    return True