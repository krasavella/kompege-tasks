from itertools import product
k = 0
for x in sorted(product('КАЧЕЛИ', repeat =6)):
    k += 1
    if k % 2 == 0 and x[0] not in 'ЧЛ' and x.count('И') == 1 and x.count('Л') == 2:
        print(k)
