ch = []
for x in range(2025,1, -1):
    a = 5**2025 + 5**200 - x
    k = 0
    while a > 0:
        if a % 5 == 4:
            k += 1
        ch.append([k, x]) # можно и без этого, можно просто k аппендить
        a //= 5
print(max(ch))

# ответ 1876


