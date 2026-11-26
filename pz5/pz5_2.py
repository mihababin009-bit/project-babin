#вариант 2
#Описать функцию Mean(параметры), вычисляющую среднее арифметическое
#AMean = (X+Y)/2 и среднее геометрическое GMean = sqrt(X * Y) двух положительных
#чисел X и Y. С помощью этой функции найти среднее арифметическое и среднее
#геометрическое для пар (A, B), (A, C), (A, D), если даны A, B, C, D.

def Mean(X, Y):
    AMean = (X + Y) / 2
    GMean = (X * Y) ** 0.5
    return AMean, GMean


a = input("Введите положительное число A: ")
while not type(a) == float or a <= 0:   # проверка типа и условия A > 0
    try:
        a = float(a)
        if a <= 0:
            print('Ошибка, число должно быть больше 0! ')
            a = input('Введите положительное число A: ')
    except ValueError: # при ошибке
        print('Ошибка, введите число! ')
        a = input('Введите число: ')

b = input("Введите положительное число B: ")
while not type(b) == float or b <= 0:   # проверка типа и условия B > 0
    try:
        b = float(b)
        if b <= 0:
            print('Ошибка, число должно быть больше 0! ')
            b = input('Введите положительное число B: ')
    except ValueError: # при ошибке
        print('Ошибка, введите число! ')
        b = input('Введите число: ')

c = input("Введите положительное число C: ")
while not type(c) == float or c <= 0:   # проверка типа и условия C > 0
    try:
        c = float(c)
        if c <= 0:
            print('Ошибка, число должно быть больше 0! ')
            c = input('Введите положительное число C: ')
    except ValueError: # при ошибке
        print('Ошибка, введите число! ')
        c = input('Введите число: ')

d = input("Введите положительное число D: ")
while not type(d) == float or d <= 0:   # проверка типа и условия D > 0
    try:
        d = float(d)
        if d <= 0:
            print('Ошибка, число должно быть больше 0! ')
            d = input('Введите положительное число D: ')
    except ValueError: # при ошибке
        print('Ошибка, введите число! ')
        d = input('Введите число: ')

amean_ab, gmean_ab = Mean(a, b)
print(f"Пара (A, B): AMean = {amean_ab}, GMean = {gmean_ab}")

amean_ac, gmean_ac = Mean(a, c)
print(f"Пара (A, C): AMean = {amean_ac}, GMean = {gmean_ac}")

amean_ad, gmean_ad = Mean(a, d)
print(f"Пара (A, D): AMean = {amean_ad}, GMean = {gmean_ad}")
