from functools import cache
def f(a,b):
    if a > b: return 0
    if a == b: return 1
    des = a // 10 % 10
    ed = a % 10
    sot = a // 100
    if des > ed:
        a = str(sot) + str(ed) + str(des)
        a = int(a)


# Ответ: по коду определить нельзя. Решение не закончено, начальное и конечное числа не заданы.
