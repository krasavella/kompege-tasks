from functools import cache

@cache
def f(a,b,k):
    if a > b: return 0
    if a == 35: k += 1
    if a == b and k >= 1: return 1
    c = str(a)
    if c.count('1') == 0: return f(a+1,b,k)
    else: return f(a + 1,b,k) + f(int(c.replace('1','3')),b,k)
print(f(13,72,0))

