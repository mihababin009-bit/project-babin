#Вариант 2
#Даны два целых числа A и B (A < B). Вывести в порядке убывания все целые числа,
#расположенные между A и B (не включая числа A и B), а также количество N этих
#чисел.

a = input("Введите число A: ")
while not type(a) == int:   # проверка типа
    try:
        a = int(a)
    except ValueError: # при ошибке
        print('Ошибка, введите число! ')
        a = input('Введите число: ')

b = input("Введите число B (больше A): ")
while not type(b) == int or b <= a:   # проверка типа и условия A < B
    try:
        b = int(b)
        if b <= a:
            print('Ошибка, число B должно быть больше A! ')
            b = input('Введите число B (больше A): ')
    except ValueError: # при ошибке
        print('Ошибка, введите число! ')
        b = input('Введите число: ')

current = b - 1
n = 0

while current > a:
    print(current, end=" ")
    current -= 1
    n += 1

print("\nколичество чисел n: ", n)
