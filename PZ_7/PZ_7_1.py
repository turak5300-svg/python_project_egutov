#дана строка ,подсчитатьколичество содержащихся в ней цифр
text = input('Введите строку')
count = 0
for sym in text:
    if sym in "0123456789":
        count += 1
print("Количество цифр:", count)