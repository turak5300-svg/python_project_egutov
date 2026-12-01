# Вариант 13
#1. Дана строка. Подсчитать количество содержащихся в ней цифр.
import random

def PrintList(d):
    for element in d:
        print(element, end=' ')
    print()

List_4 = []
while True:
    try:
        d = int(input('Введи размер массива: '))
        break
    except ValueError:
        print('Неправильно ввели!')

t = 0
while t < d:
    List_4.append(chr(random.randint(65, 122)))  # и заглавные, и строчные
    t += 1

print('Исходный массив:')
PrintList(List_4)

h = 0
for i in List_4:
    if i.isalpha():
        h += 1
print('Количество букв:', h)

New_String = ''.join(List_4)
print('Переводим буквы в нижний регистр:', New_String.lower())