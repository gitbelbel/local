#MODULES AGENCES
from deploiement.models import Agences, Deploiements 
from equipement.models import Articles


import os
import subprocess
# from agence_package.operations import ajoute_deux

#import pdir


#### GET AGENCE NAME
def agenceName(pk):
    return Agences.objects.get(id=pk).name

#### GET DEPLOIEMENT NAME
def deploiementName(pk):
    return Deploiements.objects.get(id=pk).name

#### GET ARTICLE NAME
def articleName(pk):
    return Articles.objects.get(id=pk).name


# from func import *

def ajout2():
    return ajoute_deux(8)



def ping222():
    # os.system("echo Hello from the other side!")
    cmd_run = subprocess.Popen("dir", shell=True, stdout=subprocess.PIPE, text=True, stdin =subprocess.PIPE)
    subprocess_return = cmd_run.stdout.read() 
    print(subprocess_return)
    ###
    
    # Fetch output
    for line in subprocess_return.splitlines:
        print(line.strip())     

    return

def ping(ip_agence):
    cmd_run = subprocess.Popen("ping " + ip_agence, shell=True, stdout=subprocess.PIPE, text=True, stdin =subprocess.PIPE)
    subprocess_return = cmd_run.stdout.read() 
    ###
    # Fetch output
    # for line in subprocess_return.splitlines:
    #     print(line.strip())     

    return subprocess_return.splitlines

def dir2():

    # cmd_run = subprocess.Popen("dir", shell=True, stdout=subprocess.PIPE, text=True, stdin =subprocess.PIPE)
    cmd_run = subprocess.Popen("dir", shell=True,  text=True, stdout=subprocess.PIPE, encoding="utf-8")
    
    # with cmd_run as proc:
    #     proc.stdout.read()

    out = subprocess.Popen("dir", shell=True,  text=True, stdout=subprocess.PIPE, encoding="utf-8").stdout.read()
    print()
    # subprocess_return = cmd_run.stdout.read()
    ###.
   
    # Fetch output
    # for line in subprocess_return.splitlines:
    #     print(line.strip())     
    # print(cmd_run.stdout.readlines())
    # return stdout.read()
    return subprocess.Popen("dir", shell=True, text=True, stdout=subprocess.PIPE, encoding="utf-8").stdout.read()


def dir():
    # cmd_run = subprocess.Popen("dir", shell=True, text=True, stdout=subprocess.PIPE, encoding="utf-8").stdout.read().format
    # print( *dir(list), sep='\n' )
    with os.popen("dir") as f:
        #return f.readlines()
        return f.readlines()
    # return cmd_run