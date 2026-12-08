# https://kompege.ru/task?id=31508

from math import *
len = 157
cnt = 12450
mem = 955 * 1024
for i in range(10000,0,-1):
    if ceil(i * len / 8) * cnt <= mem:
        print(2**i)
        break

# Ответ: 8
