# 画出两个不相交的或相切的两个圆并隐藏画笔
import turtle
t = turtle.Turtle()
t.hideturtle()
t.circle(50)
t.penup()
t.goto(100,0)
t.pendown()
t.circle(50)
turtle.done()