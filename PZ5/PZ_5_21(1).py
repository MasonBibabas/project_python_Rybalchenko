# Составить функцию, которая выполнит суммирования числового ряда.


def приколы(n, m):   
    total = 0
    i = n
    while i <= m:
        total += i
        i += 1
    return total


try:
    n = int(input("Введите начало ряда n: "))
    m = int(input("Введите конец ряда m: "))
    if n > m:
        raise ValueError("n должно быть меньше или равно m")
    print("Сумма ряда:", приколы(n, m))
except ValueError:
    print("Что-то пошло не так")
