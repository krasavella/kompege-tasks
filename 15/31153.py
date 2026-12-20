# https://kompege.ru/task?id=31153

def f(x):
    B = 290 <= x <= 750
    C = 135 <= x <= 675
    A = a1 <= x <= a2
    return (not(B) and C) <= ((not(A) and C) <= B)

n = []
for a1 in [135,290,675,750]:
    for a2 in [135,290,675,750]:
        if a2 > a1:
            if all(f(x) == 1 for x in range(1,10**6)):
                n.append(a2-a1)  # у нас требуют длину отрезка, вот мы ее и вычисляем
print(min(n))

# Ответ: 155
