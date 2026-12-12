from string import *
b = []
for x in (digits+ascii_uppercase)[:14]:
    for y in (digits+ascii_uppercase)[:14]:
        a = int(f'14{y}5{x}2',14) + int(f'31{x}2{y}3',14)
        s = int(x,14) + int(y,14)
        if a % 9 == 0:
            b.append([s, int(x,14), a])
print(max(b)[2]//9)

# ответ 266657
            

