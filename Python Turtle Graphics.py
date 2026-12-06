import turtle

t = turtle.Turtle()
t.pensize(3)
t.color("black")

side_length = 150
gap = 20

t.penup()
t.goto(-side_length / 2 + gap, side_length / 2)
t.pendown()
t.forward(side_length - 2 * gap)

t.penup()
t.goto(side_length / 2, side_length / 2 - gap)
t.setheading(270)
t.pendown()
t.forward(side_length - 2 * gap)

t.penup()
t.goto(side_length / 2 - gap, -side_length / 2)
t.setheading(180)
t.pendown()
t.forward(side_length - 2 * gap)

t.penup()
t.goto(-side_length / 2, -side_length / 2 + gap)
t.setheading(90)
t.pendown()
t.forward(side_length - 2 * gap)

turtle.done()