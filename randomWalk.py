import turtle as t
import random
screen= t.Screen()
tim = t.Turtle()

t.colormode(255) #color-> red,blue,green
"""colours = ["red", "blue", "green", "yellow", "orange",
           "purple", "pink", "cyan", "magenta", "gold",
           "turquoise", "coral", "lime", "salmon", "violet",
           "navy", "maroon", "indigo", "chocolate", "hotpink"]"""
direction =["right","left","up","down"]
tim.width(7)
while True:
    tim.forward(100)
    move = random.choice(direction)
    red=random.randint(0,255)
    green=random.randint(0,255)
    blue=random.randint(0,255)
    color=(red,blue,green)
    tim.color(color)

    if move == "right":
        tim.setheading(0)
    elif move == "left":
        tim.setheading(180)
    elif move == "up":
        tim.setheading(90)
    elif move == "down":
        tim.setheading(270)

screen.exitonclick()


