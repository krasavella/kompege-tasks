a = 5**2026 + 5**1013 - 25
f = ''
while a > 0:
    f = str(a%5) + f
    a //= 5
print(f.count('4'))
