# https://kompege.ru/task?id=23854

from ipaddress import *
net = ip_network('45.172.106.203/255.255.252.0',0)
print(net[1])

# Ответ: 451721041 (45.172.104.1).
