#海龟作图
import turtle
#导入海龟库
t=turtle.Pen()
colors=['red','blue','yellow','green','purple','orange']
#建立颜色库
for x in range(0,100,1):
    t.forward(x)
    t.left(61)
    t.pencolor(colors[x%6])
    t.speed(x/6)
    t.width(x/20)
#画彩色螺旋线
print('画图结束......')