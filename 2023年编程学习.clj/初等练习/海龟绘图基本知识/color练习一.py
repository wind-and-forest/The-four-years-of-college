#color练习一
import turtle
t= turtle.Turtle()
turtle.bgcolor('yellow')
t.pensize(10)
t.fillcolor('blue')
t.begin_fill()
for i in range(4):
    t.fd(100)
    t.rt(90)
t.end_fill()
turtle.done()