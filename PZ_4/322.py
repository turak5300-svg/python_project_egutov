A = input("Введите вещественное число A: ")
while type(A) != float:
    try:
        A = float(A)
    except ValueError:
        print("Неправильно ввели!")
        A = input("Введите вещественное число A: ")

N = input("Введите целое число N (>0): ")
while type(N) != int:
    try:
        N = int(N)
        if N <= 0:
            print("N должно быть больше 0!")
            N = input("Введите целое число N (>0): ")
    except ValueError:
        print("Неправильно ввели!")
        N = input("Введите целое число N (>0): ")

power = 1.0      # текущая степень A (сначала A^0 = 1)
summa = 0.0      # накопленная сумма
i = 0            # счётчик степени

while i <= N:
    summa += power      # добавляем текущую степень к сумме
    power *= A          # готовим следующую степень
    i += 1

print(f"Сумма 1 + A + A^2 + ... + A^{N} = {summa}")