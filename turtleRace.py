from turtle import Turtle , Screen

screen=Screen()
screen.setup(width=500,height=400)
#user_guess=screen.textinput(title="Make your bet",prompt="Which color turtle will win race")
colors = ["red", "blue", "green", "yellow", "orange", "purple"]
y_position=[-140,-110,-80,-50,-20,10]
for turtle_index in range(0,6):
    tim=Turtle(shape="turtle")
    tim.color(colors[turtle_index])
    tim.penup()
    tim.goto(x=-190,y=y_position[turtle_index])



screen.exitonclick()