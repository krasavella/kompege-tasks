from string import *
for x in range(1,50001):
    a = 12**100 + 12**50 - x
    k = 0
    f = ''
    while a > 0:
        f = str(a%12) + f
        if a % 12 == 11:
            k += 1
        a //= 12
    if k == 46 and sum(map(int, f)) % 7 == 0:
        print(x)
