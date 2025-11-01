import random

random_num = random.randint(1, 100)
print(f'Ответ: {random_num}')
print('Добро пожаловать в игру <<Угадай число>> \nЯ загадываю число от 1 до 100.\nТы должен угадать это число.')
print('Вы можете написать 0 чтобы выйти из игры')
print('-----------------------')
print('Пожалуйста, выберите уровень сложности:\n1. Легкий (10 попыток)\n2. Средний (5 попыток)\n3. Сложный (3 попытки)')

while True:
    try:
        difficult = int(input('Выберите уровень сложности: '))

        if difficult == 1:
            attempts = 10
            print('-----------------------')
            print(f'Отлично!вы выбрали Лёгкий уровен сложности.\nДавайте начнём игру. У вас есть {attempts} попыток')
        elif difficult == 2:
            attempts = 5
            print('-----------------------')
            print(f'Отлично!вы выбрали Лёгкий уровен сложности.\nДавайте начнём игру. У вас есть {attempts} попыток')
        elif difficult == 3:
            attempts = 3
            print('-----------------------')
            print(f'Отлично!вы выбрали Лёгкий уровень сложности.\nДавайте начнём игру. У вас есть {attempts} попытки')
        else:
            print('Неверный вариант.\nПопробуйте ещё:')
            continue

        tries = 0
        while attempts > 0:
            tries += 1
            answer = int(input("Введите ваше число: "))
            if answer == 0:
                print('-----------------------')
                print('Вы вышли из игры')
                break
            elif answer == random_num:
                print('-----------------------')
                print(f'Вы отгадали загаданное число с {tries} попытки')
                break
            elif answer < random_num:
                attempts -= 1
                print('-----------------------')
                print(f'Неверно!\nЗагаданное число больше {answer}. Осталось  {attempts} попыток')
            elif answer > random_num:
                attempts -= 1
                print('-----------------------')
                print(f'Неверно!\nЗагаданное число меньше {answer}. Осталось  {attempts} попыток')
        else:
            print('-----------------------')
            print('Попытки закончились :(. Вы проиграли.')



    except ValueError:
        print("Пожалуйста, введите число!")
    except KeyboardInterrupt:
        print("\nИгра прервана.")
        break