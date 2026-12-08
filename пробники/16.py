from sys import setrecursionlimit
setrecursionlimit(10**6)
def f(n):
    if n > 27:
        return 1360 + f(n-4)
    if n < 28:
        return 5 * (g(n-8) - 41)
def g(n):
    if n < 206410:
        return -2 + g(n+11)
    if n > 206409:
        return 32 + n/10

print(f(917))

# Ответ: 218810
