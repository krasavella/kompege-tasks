from string import *
for x in range(1,50001):
    a = 13**90 + 13**55 - x
    k = 0
    f = ''
    while a > 0:
        f = (digits + ascii_uppercase)[a%13] + f
        if a % 13 == 12:
            k += 1
        a //= 13
    if sum(int(c, 13) for c in f) % 5 == 0 and k == 51:
        print(x)
