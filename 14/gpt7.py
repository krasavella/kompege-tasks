from string import *
for x in (digits+ascii_uppercase)[:27]:
    for y in (digits+ascii_uppercase)[:27]:
        a = int(f'5{x}7{y}3', 27) + int(f'2{y}4{x}8', 27)
        r = int(x,27) * int(y,27)
        if a % 41 == 0 and x != y:
            print(x,y,r, a//41)
