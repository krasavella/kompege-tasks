for x in range(10000,1,-1):
    k = 0
    a = 7**150 + 7**100 - x
    while a > 0:
        if a % 7 == 6:
            k += 1
        a //= 7
    if k == 95:
        print(x)
        break

