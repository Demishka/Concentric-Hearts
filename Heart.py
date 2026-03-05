import turtle
import math

t = turtle.Turtle()
t.color("red")
t.speed(0)
turtle.bgcolor("black")

# Turn off automatic drawing updates
turtle.tracer(4)

def corazon(n):
    x = 16 * math.sin(n) ** 3
    y = 13 * math.cos(n) - 5 * math.cos(2*n) - 2*math.cos(3*n) - math.cos(4*n)
    return x, y

t.penup()

# Draw multiple concentric hearts
for i in range(1, 15):
    scale = i * 1
    for n in range(0, 628, 2):
        x, y = corazon(n/100)
        t.goto(x * scale, y * scale)
        t.pendown()
    t.penup()

# Update the screen **once at the end**
turtle.update()

t.hideturtle()
turtle.done()