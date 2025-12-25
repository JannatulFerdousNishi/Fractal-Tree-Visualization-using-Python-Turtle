import turtle
import random

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Fractal Tree")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.color("orange")
t.left(90)
t.penup()
t.goto(0, -250)
t.pendown()

def draw_branch(length):
    if length < 5:
        return

    if length < 20:
        t.color("yellow")
    else:
        t.color("orange")

    t.forward(length)

    angle = random.randint(15, 30)
    reduction = random.uniform(0.6, 0.8)

    t.left(angle)
    draw_branch(length * reduction)

    t.right(angle * 2)
    draw_branch(length * reduction)

    t.left(angle)
    t.backward(length)

draw_branch(120)
turtle.done()
