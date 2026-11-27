# Найти сумму всех элементов списка, кроме элементов с номерами от K до L.

import random

try:
    n = int(input("N: "))
    k = int(input("K: "))
    l = int(input("L: "))
    if not (1 < k < l < n):
        raise ValueError("нужно 1 < K < L < N")

    a = [random.randint(-50, 50) for _ in range(n)]
    print("Список:", a)

    total = sum(a[:k]) + sum(a[l + 1:])
    print("Сумма вне K..L:", total)

except ValueError as e:
    print("Ошибка:", e)
