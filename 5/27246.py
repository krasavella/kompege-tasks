def g(N):
    n = ''
    while N > 0:
        n = str(N % 3) + n
        N //= 3
    return n

def f(N):
    n = g(N)
    z = sum(map(int, n))
    if N % 3 == 0:
        r = '1' + n + n[-2:]
    else:
        r = n + g(z)
    return int(r,3)
print(sorted([f(N) for N in range(1,100000) if f(N) >= 950 and f(N) <= 1050]))

