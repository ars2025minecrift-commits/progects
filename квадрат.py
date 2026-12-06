import turtle

side = int(input("Введите длину стороны квадрата: "))
t = turtle.Turtle()
t.fillcolor("yellow")
t.begin_fill()
t.forward(side)
t.right(90)
t.forward(side)
t.right(90)
t.forward(side)
t.right(90)
t.forward(side)
t.right(90)

t.end_fill()

area = int(input("Введите площадь квадрата: "))
side_from_area = area ** 0.5
t.penup()
t.goto(side + 20, 0)
t.pendown()
t.fillcolor("red")
t.begin_fill()
t.forward(side_from_area)
t.right(90)
t.forward(side_from_area)
t.right(90)
t.forward(side_from_area)
t.right(90)
t.forward(side_from_area)
t.right(90)

t.end_fill()

turtle.done()