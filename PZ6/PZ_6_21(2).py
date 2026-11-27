# Дан целочисленный список размера N. Если он является перестановкой, то есть
# содержит все числа от 1 до N, то вывести 0; в противном случае вывести номер
# первого недопустимого элемента.

import random

try:
    n = int(input("N: "))
    if n <= 0:
        raise ValueError("N > 0")

    a = [random.randint(1, n + 2) for _ in range(n)]
    print("Список:", a)

    result = 0
    for i in range(n):
        if a[i] < 1 or a[i] > n or a[i] in a[:i]:
            result = i + 1
            break
    print("Результат:", result)

except ValueError as e:
    print("Ошибка:", e)
