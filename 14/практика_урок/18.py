from string import *
b = []
for x in (digits+ascii_uppercase)[:9]:
    for y in (digits+ascii_uppercase)[:9]:
        a = int(f'5{x}1{y}7', 9) + int(f'A{x}B{y}', 12)
        if a % 17 == 0:
            b.append(a)
print(min(b))

# ответ 51238
