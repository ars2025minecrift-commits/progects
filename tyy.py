from turtle import *
from random import random

speed(0)
hideturtle()
pensize(2)

for i in range(120):
    pencolor(random(), random(), random())
    forward(i * 1.5)
    left(144)

done()