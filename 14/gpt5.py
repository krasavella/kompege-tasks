from string import *
# def f(a):
#     alf = digits + ascii_uppercase
#     n = 0
#     for c in a:
#         n = n * 23 + alf.index(c)
#     return n
for x in (digits+ascii_uppercase)[:23]:
    for y in (digits+ascii_uppercase)[:23]:
        a = int(f'7{x}3{y}2', 23) + int(f'4{y}8{x}1', 23)
        s = int(x,23) + int(y,23)
        if a % 37 == 0:
            print(x,y,s, a//37)
