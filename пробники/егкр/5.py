def f(N):
    n = bin(N)[2:]
    if n.count('1') % 2 == 0:
        r = '11' + n[2:] + '0'
    else:
        r = '10' + n[2:] + '1'
    return int(r,2)

print(min([N for N in range(1,1000) if f(N) > 231]))

