def f(x):
    P = 42 <= x <= 69
    Q = 15 <= x <= 76
    A = a1 <= x <= a2
    return (not((not(P) and Q)) <= (not(A) <= P)) <= (not(Q))

n = []
for a1 in [15,42,69,76]:
    for a2 in [15,42,69,76]:
        if a2 > a1:
            if all(f(x) == 1 for x in range(1,1000000)):
                n.append(a2-a1)
print(min(n))

