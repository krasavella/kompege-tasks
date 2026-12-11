for x in range(1,10000):
    s = 0
    a = 27**7 - 3**11 + 36 - x
    while a > 0:
        s += a % 3
        a //= 3
    if s == 22:
        print(x)
        break

# ответ 6
