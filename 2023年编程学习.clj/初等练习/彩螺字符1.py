#海龟画图
import turtle
t=turtle.Pen()
turtle.bgcolor('black')
colors=['red','yellow','blue','green']

your_text=turtle.textinput('输入窗口','输入你想绘制的数字或者字符串？')

for x in range(100):
    t.pencolor(colors[x%4])
    t.penup()
    t.forward(x*4)
    t.pendown()
    t.write(your_text)
    t.left(92)
