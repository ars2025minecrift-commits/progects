import turtle

p = int(input("Сколько заборинок нарисовать? "))

i = 1

while i <= p:
    turtle.begin_fill()
    turtle.setheading(90)
    turtle.forward(100)
    turtle.right(45)
    turtle.forward(50)
    turtle.right(90)
    turtle.forward(50)
    turtle.right(45)
    turtle.forward(100)
    turtle.end_fill()

    turtle.penup()
    turtle.pendown()

    i += 1

turtle.done()