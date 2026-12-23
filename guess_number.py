from random import randint


random_n = randint(1, 100)
print('Угадайте число от 1 до 100')

while True:
    user_n = int(input('Введите число: '))
    if user_n > random_n:
        print('Ваше число больше того, что загадано')
    elif user_n < random_n:
        print('Ваше число меньше того, что загадано')
    elif user_n == random_n:
        break

print('Отличная интуиция! Вы угадали число :)')
