import random

def get_random_array(n):
    r = []
    for i in range(n):
        a = random.randint(1, 100)
        r.append(a)
    return r

n = int(input("Сколько чисел нужно? "))
print(get_random_array(n))