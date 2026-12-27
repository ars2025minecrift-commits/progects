import random

def is_lucky(number):
    if  (100000 <= number <= 999999):
        return False

    s = str(number)
    first_sum = int(s[0]) + int(s[1]) + int(s[2])
    second_sum = int(s[3]) + int(s[4]) + int(s[5])

    return first_sum == second_sum


def get_lucky() -> int:
    while True:
        candidate = random.randint(100000, 999999)
        if is_lucky(candidate):
            return candidate


print(is_lucky)
print(get_lucky)