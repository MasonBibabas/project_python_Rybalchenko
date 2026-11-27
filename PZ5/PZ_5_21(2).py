# Описать функцию Power1(A, B) вещественного типа, находящую величину A^B
# по формуле A^B = exp(B * ln(A)). В случае нулевого или отрицательного
# параметра A функция возвращает 0. С помощью этой функции найти степени
# A^P, B^P, C^P, если даны числа P, A, B, C.


def приколы(a, b):
    if a <= 0:
        return 0
    return a ** b


try:
    p = float(input("Введите P: "))
    a = float(input("Введите A: "))
    b = float(input("Введите B: "))
    c = float(input("Введите C: "))

    print("A^P =", приколы(a, p))
    print("B^P =", приколы(b, p))
    print("C^P =", приколы(c, p))
except ValueError:
    print("Что-то пошло не так")
