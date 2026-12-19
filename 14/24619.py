from string import ascii_uppercase, digits
def f(a,base):
    alf = digits + ascii_uppercase
    n = 0
    for c in a:
        n = n * base + alf.index(c)
    return n

for x in range(1,100):
    a = f('SLADOST',36) + f('GADOST', int(f'10{x}'))
    b = f('HALLOWEEN',50-x) - 166729861760449
    if a == b:
        print(x, f('GADOST', int(f'{x}13')))
