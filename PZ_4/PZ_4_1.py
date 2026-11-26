#Дано вещественное число A и целое число N (>0). Найти A в степени N: AN = AA ...
#•A (числа A перемножаются N раз).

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

result = 1.0
i = 0
while i < N:
    result *= A
    i += 1

print(f"{A} в степени {N} = {result}")