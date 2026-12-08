from math import *
len = 314
cnt = 48916
mem = 9 * 1024 * 1024
for i in range(10000,0,-1):
    if ceil(i * len / 8) * cnt <= mem:
        print(2**i)

# Ответ: 16 (максимальная мощность алфавита по перебору).
