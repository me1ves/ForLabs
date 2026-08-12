import random

secret_number = random.randint(1, 100)
attempts = 0
max_attempts = 10

print("Я загадал число от 1 до 100. Угадай!")

while attempts < max_attempts:
    guess = int(input("Введите число: "))
    attempts += 1

    if guess < secret_number:
        print("Слишком маленькое")
    elif guess > secret_number:
        print("Слишком большое")
    else:
        print("Поздравляю, вы угадали!")
        break
else:
    print("Попытки закончились. Было загадано", secret_number)