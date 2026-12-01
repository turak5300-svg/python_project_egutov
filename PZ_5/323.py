def countInt(k):
    t = 0
    while k > 10:
        k //= 10
        t += 1
    return t
Int_Nuber = input(';ведите челое число: ')
while type(Int_Nuber) != int:
    try:
        Int_Nuber = int(Int_Nuber)
    except ValueError:
        print('Неправельно ввели')
        Int_Nuber = input('введите челое число: ')
    print('количество цифр в числе: ', countInt(Int_Nuber))