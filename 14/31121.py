# https://kompege.ru/task?id=31121

n = []
for x in range(1,2031):
    a = 5**150 + 5**100 - x
    k = 0
    while a > 0:
        if a % 5 == 0:
            k += 1
        a //= 5
        n.append([k, x])
print(max(n)[1])

# Ответ: 1875
