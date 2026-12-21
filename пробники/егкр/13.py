from ipaddress import *
ip = ip_network('137.142.233.95/255.255.255.128', 0)
i = str(ip[-2]).split('.')
i = ''.join(i)
print(i)
