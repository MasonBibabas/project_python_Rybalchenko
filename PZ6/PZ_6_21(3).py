#Найти точку из множества A, наиболее близкую к точке B

import random

try:
    n = int(input("N: "))
    bx, by = float(input("Bx: ")), float(input("By: "))
    if n <= 0: raise ValueError("N > 0")

    xs, ys = [], []
    i = 0
    while i < n:
        xs.append(random.randint(-10, 10))
        ys.append(random.randint(-10, 10))
        i += 1
    print("Точки:", list(zip(xs, ys)))

    best, i = 0, 1
    while i < n:
        if (xs[i]-bx)**2 + (ys[i]-by)**2 < (xs[best]-bx)**2 + (ys[best]-by)**2:
            best = i
        i += 1
    print("Ближайшая:", xs[best], ys[best])

except ValueError as e:
    print("Ошибка:", e)
