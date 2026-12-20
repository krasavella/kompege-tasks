# https://kompege.ru/task?id=31361

def f(x):
    return (x % 33 == 0) <= ((x % a != 0) <= (x % 242 != 0))
for a in range(1,100000):
    if all(f(x) == 1 for x in range(1,1000000)):
        print(a)

# Ответ: 726
