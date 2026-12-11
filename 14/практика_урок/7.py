for x in range(400,10000):
    a = 16**560 + 16**120 - x
    k = 0
    c = hex(a)[2:]
    if c.count('0') == 442:
        print(x)
        break

# ответ 512

