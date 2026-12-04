text = input('Введите строку')
count = 0
for symbol in text:
    if symbol in "0123456789":
        count += 1
print("Количество цифр:", count)