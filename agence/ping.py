import os
import subprocess
import platform

from pdir import pdir



def ping(host):
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', host]

    response =  subprocess.call(command)
    print (response.stdout)
    # and then check the response...
    if response == '0':
        pingstatus = "DOWN DOWN"
    else:
        pingstatus = "UP UP"
    
    return pingstatus
####################

def disptexte():
    #Open file requirements.txt
    # with open("D:\\PROJ-PYT\vprojet2\agence\requirements.txt") as file:
    # dump = dump.decode('utf-8')
    with open("D://PROJ-PYT/vprojet2/agence/ping_pc.txt", encoding='utf-16') as f:
        dump = f.read()
        dump = dump.splitlines()
        lines = f.readlines()
        print(dump)
        print(lines)

    # for ip in dump:
    #     res = os.open()    


def ping_ip(ip):
    (output, error) = subprocess.Popen((['ping', ip, '-c', '2']), stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE).communicate()
    #for windows use -n instead of -c after ping, ip.
    # if b'bytes from' in output:
    #     return "UP"
    # elif b'Destination Host Unreachable' in output:
    #     return "DOWN"
    # elif error:
    #     return "DNS Error"
    # else:
    #     return "INCONNU"


# l = ''
# with open("D://PROJ-PYT/vprojet2/agence/ping_pc.txt", encoding='utf-16') as f:
#     for ip in f:
#         ip = ip.strip('\n')
#         response = ping_ip(ip)
#         result = ('%s, %s \n' % (ip, response))
#         l = l + result
#         print(result)
# file = open('output.txt', 'w')
# file.write(l)
# file.close()

####################

def check_ping():
    hostname = "10.5.15.2"
    response = os.system("ping -c 1 " + hostname)
    # and then check the response...
    if response == 0:
        pingstatus = "UP UP UP"
    else:
        pingstatus = "DOWN"
    
    return pingstatus
# 

# hostname = "10.5.15.2 "
# print(ping(hostname))
  
#############

def ping3():
    print("*******************")
    # os.system("echo Hello from the other side!")
    directories = os.system("dir")
    print(directories)

    # You could also use the os.popen() method
    # with os.popen("ls -lh") as f:
    #     print(f.readlines())


ping3()