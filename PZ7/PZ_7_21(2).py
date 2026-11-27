#Слова через точку
try:
    text = input("Строка: ")
    print("Исходная:", text)
    print("Результат:", ".".join(text.split()))
except ValueError:
    print("Ошибка")
