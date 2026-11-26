#Дано вещественное число A и целое число N (>0). Используя один цикл, найти сумму
#1 + A + A2 + A3 + ... + AN.
A = input('введите вещественное число')
while type(A) != float:
    try:
        A = float(A)
    except ValueError:
        print('ну ты тип вообще не правеоьно ввел')

N = input('Введите именно целое число N (>0): ")
while type(N) != int:
    try:
        N = int(N)
    except ValueError:
        print('у ты конечно и херню написал')