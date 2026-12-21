from string import *
for x in (digits+ascii_uppercase)[:23]:
    a = int(f'14353{x}17', 23) + int(f'137{x}21', 23)
    if a % 22 == 0:
        print(a // 22)
