def max2(max,min):
    if max > min:
        return max
    return min
def max3(a,b,c):
    return max(a, max2(b,c))
a,b,c = int(input('Введите первое число: ')), int(input('Введите второе число: ')), int(input('Введите третье число: '))
print('Максималльное число: ',max3(a,b,c))