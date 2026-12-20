# https://kompege.ru/task?id=28936

def f(x,y):
    return (x*y < A) or (5 * x < y) or (486 <= x)
for A in range(1,2000000):
    if all(f(x,y) == 1 for x in range(485,0,-1) for y in range(2500,0,-1)):  # говно говнище, надо правильно подобрать, чтобы ничего не зависло
        print(A)
        break

# Ответ: 1176126
