# https://kompege.ru/task?id=29082

from sys import setrecursionlimit
setrecursionlimit(10**6)

def f(n):
    if n < 19:
        return 5
    else:
        return (n + 4) * f(n - 7)

print((f(157163)//234 + f(157149)//533)//f(157142))

# Ответ: 16588617837881
