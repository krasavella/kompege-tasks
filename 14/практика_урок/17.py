from string import *
def f(a):
    alf = digits + ascii_uppercase + ascii_lowercase
    n = 0
    for c in a:
        n = n * 37 + alf.index(c)
    return n

for x in (digits+ascii_uppercase+ascii_lowercase)[:37]:
        a = f(f'32{x}4') + f(f'5{x}29')
        if a % 63 == 0:
            print(a//63)
            break

# ответ 6901

