from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from testo import views

from django.db.models import Sum
from django.http import JsonResponse

# from mysite.core.models import City
from testo.models import City

from agence import agence_module
import agence.requettes as requettes
import pandas as pd
# import pyshark
from scapy.all import ARP, Ether, srp

import os
# import cv2
import matplotlib.pyplot as plt


##PANDAS

def panda1(request):
    name = "belbel"
    df = pd.DataFrame(
    {
        "Name": [
            "Braund, Mr. Owen Harris",
            "Allen, Mr. William Henry",
            "Bonnell, Miss. Elizabeth",
        ],
        "Age": [22, 35, 58],
        "Sex": ["male", "male", "female"],
    }
)
    # v2 = f("Salam" {name}  "SALAMM")
    a="777"
    b="bbbbbb"
    # return JsonResponse( df.values) 
    return HttpResponse(df.values)
 
# Create your views here.
def testChart(request):
    context = {}
    return render(request, 'testo/testChart.html', context)


####### PIE CHART #######
def pie_chart(request):
    labels = []
    data = []

    queryset = City.objects.order_by('-population')[:5]
    for city in queryset:
        labels.append(city.name)
        data.append(city.population)

    return render(request, 'testo/pie_chart.html', {'labels': labels, 'data': data, })


def home2(request):
    return render(request, 'testo/population_chart.html')

####### POPULATION #######
def population_chart222(request):
    labels = []
    data = []

    queryset = City.objects.values('country__name').annotate(country_population=Sum('population')).order_by('-country_population')
    for entry in queryset:
        labels.append(entry['country__name'])
        data.append(entry['country_population'])
    
    return JsonResponse(data={
        'labels': labels,
        'data': data,
    })

####### POPULATION #######
def population_chart(request):
    labels = []
    data = []
    ###
    reqAgenceEtab = requettes.reqAgenceEtab()
    print(type(reqAgenceEtab))
    # dict1 = dict(reqAgenceEtab)
    # dict1 = dict(map(reversed, reqAgenceEtab))
    # print(type(dict1))

    print(type(reqAgenceEtab))
    print(reqAgenceEtab)

    case_list = []
    for entry in reqAgenceEtab:
        case = {'key1': entry[0], 'key2': entry[1], 'key3':entry[2] }
        case_list.append(case)
    list(case_list)    

    for entry in case_list:
        labels.append(entry['key2'])
        data.append(entry['key3'])



    # for entry in dict1:
    #     labels.append(entry['0'])
    #     data.append(entry['1'])


    # queryset = City.objects.values('country__name').annotate(country_population=Sum('population')).order_by('-country_population')
    # for entry in queryset:
    #     labels.append(entry['country__name'])
    #     data.append(entry['country_population'])
    
    return JsonResponse(data={
        'labels': labels,
        'data': data,
    })


####### tbChartAgence 1 #######
def tbChartAgence(request):
    return render(request, 'testo/population_chart.html')

####### tbChartAgence 2 #######
def tbChartAgenceJson(request, type):
    labels = []
    data = []
    ###
    reqAgenceEtab = requettes.reqAgenceEtab()

    case_list = []
    for entry in reqAgenceEtab:
        case = {'key1': entry[0], 'key2': entry[1], 'key3':entry[2] }
        case_list.append(case)
    list(case_list)    

    for entry in case_list:
        labels.append(entry['key2'])
        data.append(entry['key3'])
    
    return JsonResponse(data={
        'labels': labels,
        'data': data,
    })

def scannetwork(request):

    # IP Address for the destination
    print("example target ip >>> (192.168.0.1/24)")
    # target_ip = input(str("please enter target_ip : " ))
    # target_ip = "10.5.111.1/24"
    target_ip = "192.168.1.1/24"

    # create ARP packet
    arp = ARP(pdst=target_ip)
    # create the Ether broadcast packet
    # ff:ff:ff:ff:ff:ff MAC address indicates broadcasting
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    # stack them
    packet = ether/arp

    result = srp(packet, timeout=3, verbose=0)[0]

    # a list of clients, we will fill this in the upcoming loop
    clients = []

    for sent, received in result:
        # for each response, append ip and mac address to `clients` list
        clients.append({'ip': received.psrc, 'mac': received.hwsrc})

    # print clients
    print("Available devices in the network:")
    print("IP" + " "*18 +"MAC")
    for client in clients:
        print("{:16}    {}".format(client['ip'], client['mac']))
    return HttpResponse(clients)    


#####ALBUM
def album1(request ):
    path = "media"
    images = os.listdir(path)

    img_data=[]
    for img in images:
        img_arr = cv2.imread("abeille.gif"  )
# "os.path.join(path, img)"
        # img = cv2.imread('image.jpg', dtype=float)

        img_data.append(img_arr)
            

    # plt.figure(figsize=(10,10))
    # for i in range(len(img_data)):
    #     plt.subplot(6,4,i+1)
    #     plt.imshow(img_data[i])        

    # for i in range(11):
    #     plt.subplot(6,4,i+1)
    #     plt.imshow(img_data[i])          
    return HttpResponse(img_data)    
