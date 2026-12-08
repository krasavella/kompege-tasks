from itertools import product
k = 0
s = 0
for i in product(sorted('СОЛНЦЕ'), repeat = 6):
    k += 1
    if k % 2 == 0 and i[0] not in 'ОЕ' and i.count('Ц') == 2:
        s += 1

print(s)

# Ответ: 4025
