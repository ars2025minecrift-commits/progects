import time
import random

print("Проверка скорости набора текста. Введи следующую фразу. Я засеку время…")
time.sleep(1)
print("На старт…")
time.sleep(1)
print("Внимание…")
time.sleep(1)
print("Начали…")

messages = ["Не буди лихо, пока оно тихо.", "Друг познается в беде.", "В тихом омуте черти водятся.", "В гостях хорошо, а дома лучше."]

rm = random.choice(messages)

print(rm)

start_time = time.time()

text = input()

end_time = time.time()

chars_count = len(text)

seconds = end_time - start_time

if seconds == 0:
    print("Ошибка: время не может быть нулём.")
else:
    speed = chars_count / seconds
    speed_rounded = round(speed, 6)
    print(f"Вы ввели {chars_count} символов за {seconds:.6f} секунд. Это {speed_rounded} символов в секунду.")

if text == rm:
    print("Ты не допустил ни одной ошибки!")
else:
    print("Проверь свой текст ещё раз!")

    user_text = text
    correct_text = rm
    max_len = max(len(user_text), len(correct_text))
    has_errors = False

    for i in range(max_len):
        u_char = user_text[i] if i < len(user_text) else None
        c_char = correct_text[i] if i < len(correct_text) else None

        pos = i + 1

        if u_char != c_char:
            has_errors = True
            if u_char is None:
                print(f'На позиции {pos} не хватает символа: должно быть "{c_char}"')
            elif c_char is None:
                print(f'На позиции {pos} лишний символ: вы написали "{u_char}"')
            else:
                print(f'Ошибка на позиции {pos}: вы написали "{u_char}" вместо "{c_char}"')

    if not has_errors:
        print("Ошибок не найдено!")