print('x y z w')
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                if ((z <= y) and not(w) and x):
                    print(x,y,z,w)

# Ответ: при F = 1 строки в порядке x y z w: 1 0 0 0, 1 1 0 0, 1 1 1 0.
# Для определения порядка столбцов нужна таблица из условия.
