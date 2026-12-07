# Задание 2
#
# Операнды арифметического выражения (3x7A)₁₉ + (2Ax5)₁₉ записаны в 19-ричной системе счисления.
#
# Определи наименьшее значение цифры x, при котором значение выражения кратно 17.
#
# В ответе укажи частное от деления значения выражения на 17 в десятичной системе счисления.

from string import *
# def f(a):
#     n = 0
#     alf = digits + ascii_uppercase + ascii_lowercase
#     for c in a:
#         n = n * 19 + alf.index(c)
#     return n

for x in (digits + ascii_uppercase)[:19]:
    a = int(f'3{x}7A', 19) + int(f'2A{x}5', 19)
    if a % 17 == 0:
        print(x, a//17)

