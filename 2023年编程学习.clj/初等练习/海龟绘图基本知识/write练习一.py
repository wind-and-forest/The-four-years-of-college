#write练习一
import turtle
t = turtle.Turtle()
t.penup()
t.goto(-200,0)
t.pendown()
t.write('归来去兮，\n田园将芜胡不归？\n既自以心为形役,\n奚惆怅而独悲。',font=('微软雅黑',30),align = 'left')
t.goto(-300,-300)
t.dot(90)
turtle.done()