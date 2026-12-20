k = 0
for x in range(10,67):
    for y in range(x):
        a = 7 * 67**4 + 3 * 67**3 + x * 67**2 + 67 + 1
        b = 4 * x**3 + 9 * x**2 + y * x + 6
        k += 1
print(k)
