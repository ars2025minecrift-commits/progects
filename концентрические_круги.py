import turtle

t = turtle.Turtle()
t.speed(2)
t.hideturtle()

colors = [
    '#2E8B57',
    '#FF1493',
    '#7CFC00',
    '#4169E1',
    '#6B8E23',
    '#9400D3',
    '#00FFFF',
    '#8B4513',
    '#48D1CC',
]

start_radius = 180
step = 18

for i in range(len(colors)):
    t.penup()
    t.goto(0, -start_radius + i * step)
    t.pendown()
    t.color(colors[i])
    t.begin_fill()
    t.circle(start_radius - i * step)
    t.end_fill()

t.penup()
t.goto(-15, -10)
t.pendown()
t.color('#2E8B57')
t.begin_fill()
t.setheading(270)
for _ in range(3):
    t.forward(20)
    t.left(120)
t.end_fill()

turtle.done()