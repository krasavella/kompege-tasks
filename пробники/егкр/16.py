from functools import cache
from sys import setrecursionlimit
setrecursionlimit(10**6)

@cache
def f(n):
    if n <= 2:
        return 2
    else:
        return f(n-1) + f(n-2) + (-1)**n * n
print(f(2034) - f(2033) - f(2031) - f(2030))
