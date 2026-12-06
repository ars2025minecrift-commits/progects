import turtle
import random

screen = turtle.Screen()
screen.title("Гонка черепашек")
screen.bgcolor("white")

a = turtle.Pen()
b = turtle.Pen()

a.color("red")
a.shape("turtle")
a.speed(1)
a.penup()
a.goto(-200, 100)
a.pendown()

b.color("blue")
b.shape("turtle")
b.speed(1)
b.penup()
b.goto(-200, -100)
b.pendown()

finish_line = turtle.Pen()
finish_line.color("green")
finish_line.penup()
finish_line.goto(200, -200)
finish_line.pendown()
finish_line.setheading(90)
finish_line.forward(400)
finish_line.hideturtle()

while True:
    a.forward(random.randint(1, 10))
    b.forward(random.randint(1, 10))
    if a.xcor() >= 200 or b.xcor() >= 200:
        break

if a.xcor() >= 200 and a.xcor() > b.xcor():
    print("Красная черепашка победила!")
elif b.xcor() >= 200 and b.xcor() > a.xcor():
    print("Синяя черепашка победила!")
else:
    print("Ничья!")


screen.mainloop()