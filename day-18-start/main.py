from turtle import Turtle
#Alternaive -> import turtle at t
#              tim=t.Turle() 
tim = Turtle()

tim.shape("turtle")
tim.color("red")
n=3
for i in range (6):
    for i in range(n):
        tim.forward(100)
        tim.right(360/n)
    n=n+1













screen= Screen()
screen.exitonclick()