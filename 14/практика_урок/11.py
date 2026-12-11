for x in range(10000,1, -1):
    a = 12 * 17**12 + 13 * 17**7 - x
    k = 0
    while a > 0:
        if a % 17 > 9:
            k += 1
        a //= 17
    if k == 9:
        print(x)
        break

# ответ 9935

