import turtle
import random

t = turtle.Turtle()
t.speed(0)

for _ in range(10):
    t.penup()
    t.goto(random.randint(-200, 200), random.randint(-200, 200))
    t.pendown()
    radius = random.randint(20, 100)
    t.fillcolor(random.random(), random.random(), random.random())
    t.pencolor(random.random(), random.random(), random.random())
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

turtle.done()
