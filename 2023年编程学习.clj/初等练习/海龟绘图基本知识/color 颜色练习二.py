#color 颜色练习二
import turtle
t = turtle.Turtle()
turtle.bgcolor('black')
t.pensize(10)
t.pencolor('red')
for i in range(5):
    t.forward(100)
    t.left(72)
t.penup()
t.goto(300,0)
t.pendown()
t.pencolor('yellow')
t.fillcolor('yellow')
t.begin_fill()
for i in range(6):
    t.forward(100)
    t.left(60)
t.end_fill()
t.penup()
t.goto(500,0)
t.pendown()
t.dot('white')

turtle.done()