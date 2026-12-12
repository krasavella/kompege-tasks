from string import *
b = []
for x in (digits+ascii_uppercase)[1:30]:
    for y in (digits+ascii_uppercase)[:20]:
        a = int(f'{x}11{x}2{x}3{x}4',30) - int(f'11{y}2{y}3{y}4{y}',20)
        s = 0
        while a > 0:
            s += a % 9
            a //= 9
            b.append(s)

print(max(b))

# ответ 85
