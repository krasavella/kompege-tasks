from string import *
for x in (digits+ascii_uppercase)[:24]:
        a = int(f'4M{x}F', 24) + int(f'265AFDN{x}',24) + int(f'N4{x}931B3L',24) + int(f'NG{x}4F',24) + int(f'FKJB5{x}IK',24)
        if a % 23 == 0:
            print(a//23)
            break
# ответ 114549282042
