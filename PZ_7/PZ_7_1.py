# Вариант 13
#1. Дана строка. Подсчитать количество содержащихся в ней цифр.
text = input('ВЕДИТЕ СТРОКУ: ')
count = O
for symbol in text :
    if symbol in '0123456789':
        count += 1
print("количество цифр:", count)
