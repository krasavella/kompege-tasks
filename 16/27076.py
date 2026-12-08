from functools import cache
from sys import setrecursionlimit
setrecursionlimit(10**6)

@cache
def f(n):
    if n < 43:
        return g(n+4)
    else:
        return 2*f(n-2)-f(n-4) + 2

@cache
def g(n):
    if n < 11240:
        return g(n+3) + 2
    else:
        return q(n)

@cache
def q(n):
    if n < 21:
        return n+4
    else:
        return q(n-4) + 2

for n in range(1,2100):
    f(n)
    g(n)
    q(n)

print(f(2026))

# Ответ: 998154
