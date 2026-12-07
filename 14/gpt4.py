a = 9**150 + 9**80 - 9**20 - 15
k = 0
while a > 0:
    if a % 9 == 8:
        k += 1
    a //= 9
print(k)
