n = []
for x in range(1,1951):
    a = 72070 + 7400 - x
    k = 0
    while a > 0:
        if a % 9 == 0:
            k += 1
        a //= 9
        n.append([k, x])
print(max(n))

# ответ 4
