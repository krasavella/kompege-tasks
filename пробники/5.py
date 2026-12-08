def g(N):
    n = ''
    while N > 0:
        n = str(N%7)+n
        N //= 7
    return n

def f(N):
    n = g(N)
    if n.count('2') % 2 == 0:
        r = n + '555'
    else:
        r = '1' + n
    return int(r, 7)

print(max([N for N in range(1,10000) if f(N) < 3799]))

# Ответ: 1395
