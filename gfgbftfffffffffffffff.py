import random

def get_random_array(n):
    r = []
    for i in range(n):
        a = random.randint(1, 100)
        r.append(a)
    return r

n = int(input("Сколько чисел нужно? "))
print(get_random_array(n))

def reverse(r):
    return list[r::-1]

original_list = [1, 2, 3, 4, 5]
reversed_list = reverse(original_list)

print("Исходный список:", original_list)
print("Обратный список:", reversed_list)