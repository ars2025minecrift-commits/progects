import math

numbers_input = input("Введите список чисел через пробел:")
numbers = [int(x) for x in numbers_input.split()]

product = math.prod(numbers)

print(f"Произведение всех чисел: {product}")

vowels = {'а', 'е', 'ё', 'и', 'о', 'у', 'ы', 'э', 'ю', 'я'}

names_input = input("Введите имена учащихся через пробел:")
names = names_input.split()

vowel_names = [name for name in names if name[0].lower() in vowels]

print("Имена, начинающиеся на гласную:")
for name in vowel_names:
 print(name)

rainbow_colors = ["красный", "оранжевый", "желтый", "зеленый", "голубой", "синий", "фиолетовый"]

print("Цвета радуги:")
for index, color in enumerate(rainbow_colors, start=1):
 print(f"{index}. {color}")