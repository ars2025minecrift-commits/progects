import turtle

screen = turtle.Screen()
screen.setup(1200, 900)
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.pensize(1)

shapes = [
    ("circle", 0, 200, 150, 20),
    ("triangle", -150, -100, 120, 24),
    ("square", 200, -100, 100, 20),
]

colors = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "magenta", "cyan"]

for shape_idx in range(len(shapes)):
    shape_type, center_x, center_y, radius, num_items = shapes[shape_idx]
    print(f"Рисую {shape_type} из узоров...")

    for i in range(num_items):
        if shape_type == "circle":
            angle = i * 360 / num_items
            t.penup()
            t.goto(center_x, center_y)
            t.setheading(angle)
            t.forward(radius)
            pat_x = t.xcor()
            pat_y = t.ycor()
        elif shape_type == "triangle":
            side_length = radius * (3 ** 0.5)
            perimeter = 3 * side_length
            distance = (i / num_items) * perimeter
            side = int(distance / side_length)
            pos_on_side = (distance % side_length) / side_length
            if side == 0:
                start_angle = 90
                end_angle = 210
            elif side == 1:
                start_angle = 210
                end_angle = 330
            else:
                start_angle = 330
                end_angle = 90 + 360
            angle = start_angle + (end_angle - start_angle) * pos_on_side
            t.penup()
            t.goto(center_x, center_y)
            t.setheading(angle)
            t.forward(radius)
            pat_x = t.xcor()
            pat_y = t.ycor()
        elif shape_type == "square":
            side_length = radius * (2 ** 0.5)
            perimeter = 4 * side_length
            distance = (i / num_items) * perimeter
            side = int(distance / side_length)
            pos_on_side = (distance % side_length) / side_length
            if side == 0:
                start_angle = 45
                end_angle = 135
            elif side == 1:
                start_angle = 135
                end_angle = 225
            elif side == 2:
                start_angle = 225
                end_angle = 315
            else:
                start_angle = 315
                end_angle = 45 + 360
            angle = start_angle + (end_angle - start_angle) * pos_on_side
            t.penup()
            t.goto(center_x, center_y)
            t.setheading(angle)
            t.forward(radius)
            pat_x = t.xcor()
            pat_y = t.ycor()

        color = colors[i % len(colors)]
        pat_size = 30

        for j in range(6):
            petal_angle = j * 60
            t.penup()
            t.goto(pat_x, pat_y)
            t.setheading(petal_angle)
            t.forward(pat_size * 0.5)
            fl_x = t.xcor()
            fl_y = t.ycor()

            t.penup()
            t.goto(fl_x, fl_y)
            t.pendown()
            t.color(color)

            for k in range(8):
                t.forward(pat_size * 0.3)
                t.backward(pat_size * 0.3)
                t.right(45)

print("Готово!")
turtle.done()