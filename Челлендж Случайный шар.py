import random

print("""
Добро пожаловать в игру “Случайный шар”! 
Правила игры: В мешке находятся 5 зелёных и 1 белый шарик. 
Игроки по очереди достают по одному шарику из мешка. 
Если игрок достал зелёный шарик — игра продолжается. 
Если игрок вытянул белый шар — он проиграл, и игра заканчивается. 
Удачи!
""")

marbles = ["green", "green", "green", "green", "green", "white"]

while True:
    try:
        players_counter = int(input("Введи количество игроков (от 2 до 3): "))
        if 2 <= players_counter <= 3:
            break
        else:
            print("Пожалуйста, введите число от 2 до 3.")
    except ValueError:
        print("Пожалуйста, введите целое число.")

taken = 0
total_balls = len(marbles)
current_player = 0

print("\nНачинаем игру! Нажмите Enter, чтобы сделать ход...")

while taken < total_balls:
    current_player = (current_player + 1) % players_counter

    input()

    chosen_marble = random.choice(marbles)
    taken += 1

    marbles.remove(chosen_marble)

    if chosen_marble == "green":
        print(f"Игрок {current_player + 1} вытянул зелёный шарик!")
    else:
        print(f"Игрок {current_player + 1} вытянул белый шарик! Проиграл!")
        break
else:
    print("Шарики закончились! Игра завершилась.")
