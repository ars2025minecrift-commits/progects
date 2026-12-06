sequence = [1, 2, 3, 4, 5]

def rotate_first_item(sequence):
    sequence = [*sequence[2:], sequence[0], sequence[1
    ]]
    return sequence

print(*rotate_first_item(sequence))