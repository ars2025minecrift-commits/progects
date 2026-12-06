import turtle
import math

# Настройка экрана
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# === СОЛНЦЕ ===
sun_x, sun_y = 200, 200
sun_radius = 40

# Желтый круг
t.penup()
t.goto(sun_x, sun_y - sun_radius)
t.pendown()
t.fillcolor("yellow")
t.pencolor("yellow")
t.begin_fill()
t.circle(sun_radius)
t.end_fill()

# Лучи солнца
num_rays = 10
ray_length = 25
for i in range(num_rays):
    angle = i * (360 / num_rays)
    rad = math.radians(angle)
    start_x = sun_x + sun_radius * math.cos(rad)
    start_y = sun_y + sun_radius * math.sin(rad)
    end_x = sun_x + (sun_radius + ray_length) * math.cos(rad)
    end_y = sun_y + (sun_radius + ray_length) * math.sin(rad)
    t.penup()
    t.goto(start_x, start_y)
    t.pendown()
    t.pencolor("yellow")
    t.width(3)
    t.goto(end_x, end_y)
t.width(1)

# === ДОМ ===
house_x, house_y = -150, -100
house_width = 200
house_height = 150

# Красное тело дома
t.penup()
t.goto(house_x, house_y)
t.pendown()
t.fillcolor("red")
t.pencolor("black")
t.begin_fill()
for _ in range(2):
    t.forward(house_width)
    t.left(90)
    t.forward(house_height)
    t.left(90)
t.end_fill()

# Серая крыша (треугольник)
roof_height = 80
t.penup()
t.goto(house_x - 10, house_y + house_height)
t.pendown()
t.fillcolor("gray")
t.pencolor("black")
t.begin_fill()
t.goto(house_x + house_width / 2, house_y + house_height + roof_height)
t.goto(house_x + house_width + 10, house_y + house_height)
t.goto(house_x - 10, house_y + house_height)
t.end_fill()

# Окно (светло-серое, разделенное на 4 части)
window_x = house_x + 30
window_y = house_y + 30
window_w = 60
window_h = 60

t.penup()
t.goto(window_x, window_y)
t.pendown()
t.fillcolor("lightgray")
t.pencolor("black")
t.begin_fill()
for _ in range(2):
    t.forward(window_w)
    t.left(90)
    t.forward(window_h)
    t.left(90)
t.end_fill()

# Разделители окна
t.penup()
t.goto(window_x + window_w / 2, window_y)
t.pendown()
t.pencolor("black")
t.goto(window_x + window_w / 2, window_y + window_h)

t.penup()
t.goto(window_x, window_y + window_h / 2)
t.pendown()
t.goto(window_x + window_w, window_y + window_h / 2)

# Дверь (светло-серая с ручкой)
door_x = house_x + house_width - 60
door_y = house_y
door_w = 60
door_h = 80

t.penup()
t.goto(door_x, door_y)
t.pendown()
t.fillcolor("lightgray")
t.pencolor("black")
t.begin_fill()
for _ in range(2):
    t.forward(door_w)
    t.left(90)
    t.forward(door_h)
    t.left(90)
t.end_fill()

# Ручка двери
t.penup()
t.goto(door_x + 10, door_y + door_h / 2)
t.pendown()
t.pencolor("black")
t.width(2)
t.goto(door_x + 10, door_y + door_h / 2 - 10)
t.width(1)

# === ДЕРЕВО ===
tree_trunk_x = 150
tree_trunk_y = -100
trunk_width = 20
trunk_height = 100

# Ствол (коричневый)
t.penup()
t.goto(tree_trunk_x, tree_trunk_y)
t.pendown()
t.fillcolor("brown")
t.pencolor("brown")
t.begin_fill()
for _ in range(2):
    t.forward(trunk_width)
    t.left(90)
    t.forward(trunk_height)
    t.left(90)
t.end_fill()

# Крона (зеленый круг)
crown_radius = 50
crown_x = tree_trunk_x + trunk_width / 2
crown_y = tree_trunk_y + trunk_height + crown_radius / 2

t.penup()
t.goto(crown_x, crown_y - crown_radius)
t.pendown()
t.fillcolor("green")
t.pencolor("green")
t.begin_fill()
t.circle(crown_radius)
t.end_fill()

turtle.done()
