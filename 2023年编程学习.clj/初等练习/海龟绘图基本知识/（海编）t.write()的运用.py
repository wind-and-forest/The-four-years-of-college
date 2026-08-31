'''
书写文字信息
用函数
t.write('文字内容1')
t.write('文字内容2',align = 'center,left,right')
t.write('文字内容3',font = ('宋体',20,'bold')) 其中bold 为加粗的意思， 20为字体大小 ，宋体为字体
t.dot(x)  画圆点 ，x为半径
t.speed(x) 控制画笔速度
'''
import turtle
t = turtle.Turtle()
t.write('床前明月光\n疑是地上霜。\n')
t.write('床前明月光\n疑是地上霜。\n',align = 'center')
t.goto(100,100)
t.write('床前明月光\n疑是地上霜。\n',font =('宋体', 20 , 'bold'),align = 'center')
turtle.done()