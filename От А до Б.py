def find_speed(kilometers, hours):
    meters = kilometers * 1000
    seconds = hours * 3600
    speed = meters / seconds
    return round(speed, 2)

print(find_speed(100, 3))  # 9.26