import math

def factorial(n):
    return math.factorial(n)

try:
    n = int(input("Введите положительное целое число: "))
    if n < 0:
        print("Ошибка: число должно быть положительным")
    else:
        print(factorial(n))
except ValueError:
    print("Ошибка: введите целое число")