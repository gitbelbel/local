import nmap

class Network(object):

    def __init__(self, ip=input("Please inpt IP :")):
        self.ip = ip

    # def get_mac_address(self):



    def __get_Mac(self, IP='192.168.1.1'):
        mac = get_mac_address(ip=IP)
        return mac



    def networkscanner(self): 
        if len(self.ip==0):
            network = '192.168.1.1/24'
        else:
            network = self.ip + '/24'

        print("Scnning......--->")

        nm = nmap.PortScanner()
        nm.scan(hosts=network, arguments='_sn')
        hosts_list = [(x, nm[x]['status']['state']) for x in nm.all_hosts()]
        for host, status in hosts_list:
            print("Host\t{}".format(host))

if __name__ == "__home__"  :
    D = Network()
    D.networkscanner()




