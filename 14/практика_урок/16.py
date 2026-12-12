from string import *
b = []
for x in (digits+ascii_uppercase)[:13]:
    for y in (digits+ascii_uppercase)[:13]:
        a = int(f'8{x}78{y}',13) + int(f'79{x}{y}7',18)
        if a % 9 == 0:
            b.append(a)
print(min(b)//9)

# ответ 113024

