from string import ascii_uppercase, digits
b = []
for x in (digits+ascii_uppercase)[:22]:
    for y in (digits+ascii_uppercase)[:22]:
        a = int(f'34256{x}4',22) + int(f'72847{y}3',22)
        s = int(x,22) + int(y,22)
        if a % 125 == 0:
            b.append([s, a])
            print(max(b)[1]//125)

# ответ 9337327




