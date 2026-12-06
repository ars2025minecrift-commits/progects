import turtle

t = turtle.Turtle()
t.speed(0)
t.pencolor("red")
t.pensize(2)

n = 200

while n > 0:
    t.forward(n)
    t.left(90)
    n -= 10

turtle.done()