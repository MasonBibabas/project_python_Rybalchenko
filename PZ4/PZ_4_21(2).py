# 2. Дано целое число N (>0). Если оно является степенью числа 3, то вывести TRUE,
#    если не является — вывести FALSE.

try:
    n = int(input("N (>0): "))
    if n <= 0:
        raise ValueError("N должно быть > 0")

    while n % 3 == 0:
        n //= 3
    print("TRUE" if n == 1 else "FALSE")
except ValueError as e:
    print(f"Ошибка: {e}")
