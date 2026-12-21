def f(a):
    n = ''
    while a > 0:
        n = str(a % 3) + n
        a //= 3
    return n

2210020
print(f(2031))
print(f(2026))
