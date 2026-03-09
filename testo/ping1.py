import subprocess
import nmap3
from django.http import HttpResponse, JsonResponse




def ping_ip(ip):
    (output, error) = subprocess.Popen((['ping', ip, '-c', '2']), stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE).communicate()
#for windows use -n instead of -c after ping, ip.
    if b'bytes from' in output:
        return "UP"
    elif b'Destination Host Unreachable' in output:
        return "DOWN"
    elif error:
        return "DNS Error"
    else:
        return "UNKNOWN"

l = ''
with open('ping_pc.txt') as f:
    for ip in f:
        ip = ip.strip('\n')
        response = ping_ip(ip)
        result = ('%s,%s \n' % (ip, response))
        print(result)
        l = l + result
        file = open('output.txt', 'w')
        file.write(l)
        file.close()

 
nmap = nmap3.Nmap()

def nmap1():
    results = nmap.scan_top_ports("localhost")
    return HttpResponse(results)

nmap1()