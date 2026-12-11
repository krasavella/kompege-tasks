from string import *
for x in (digits+ascii_uppercase)[:29]:
    a = int(f'42{x}158',29) + int(f'16{x}234',29)
    if a % 28 == 0:
        print(a//28)
        break
# ответ 3882305
