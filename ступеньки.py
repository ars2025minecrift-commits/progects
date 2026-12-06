import turtle

t = turtle.Turtle()
t.color("red")
t.speed(3)

t.penup()
t.goto(-300, -300)
t.pendown()

while t.xcor() <= 200 and t.ycor() <= 200:
    t.forward(30)
    t.left(90)
    t.forward(30)
    t.left(90)

turtle.done()