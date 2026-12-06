fruits = ['pineapple', 'lemon', 'pear', 'watermelon', 'tomato', 'apple']

first, second, *middle, penultimate, last = fruits

print(f"Первый элемент: {first}")
print(f"Второй: {second}")
print(f"Посередине: {middle}")
print(f"Предпоследний: {penultimate}")
print(f"Последний: {last}")