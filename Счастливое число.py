import random

def lucky(number):
    s = str(number)

    if len(s) != 6 or not s.isdigit():
        print("Не шестизначное число")
        return

    first_half = int(s[0]) + int(s[1]) + int(s[2])
    second_half = int(s[3]) + int(s[4]) + int(s[5])

    if first_half == second_half:
        return True
    else:
        return False

def lucky_number():
    n = random.randint(100000, 999999)
    if lucky(n):
        print(n)
    else:
        lucky_number()


lucky_number()
print(lucky(985778))