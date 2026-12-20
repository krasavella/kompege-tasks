# https://kompege.ru/task?id=24619

from string import ascii_uppercase, digits
def f(a,base):  # функция для перевода из любой сс в десятичную
    alf = digits + ascii_uppercase
    n = 0
    for c in a:  # перебор символов в исходном числе
        n = n * base + alf.index(c)  # накопленное число сдвигается на один разряд (n * base) и прибавляем значение нового разряда через alf.index(c)
    return n

for x in range(1,100):
    a = f('SLADOST',36) + f('GADOST', int(f'10{x}'))  # int, т.к. только в числовом формате. f-строка для того чтобы вставить переменную
    b = f('HALLOWEEN',50-x) - 166729861760449  # здесь f-строки нет, потому что сразу уже числовой тип данных
    if a == b:
        print(x, f('GADOST', int(f'{x}13')))  # то же самое, что и в 12 строке

# Ответ: 5687311088501708 при x = 8.
