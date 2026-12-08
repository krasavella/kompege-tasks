for p in range(16,37):
    x = int('17496', p) + int('91F83', p) + int('D9543', p)
    if x % 12 == 0:
        print(x // 12)
        break

# Ответ: 318836
