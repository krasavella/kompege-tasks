# https://kompege.ru/task?id=29347

def f(x):
    B = 22 <= x <= 40
    C = 32 <= x <= 50
    A = a1 <= x <= a2  # нужно указать, что А - отрезок по условию
    return (not(A)) <= (B == C)

n = []
for a1 in [22,32,40,50]:
    for a2 in [22,32,40,50]:
        if a2 > a1:
            if all(f(x) == 1 for x in range(1,10**6)):
                n.append(a2-a1)
print(min(n))

# Ответ: 28
