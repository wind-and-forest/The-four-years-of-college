# 成绩计算器
chinese = float(input('请输入你的语文成绩：'))
math = float(input('请输入你的数学成绩：'))
english = float(input('请输入你的英语成绩：'))
物理 = float(input('请输入你的物理成绩：'))
h = float(input('请输入你的化学成绩：'))
s = float(input('请输入你的生物成绩：'))
total = chinese + math + english + 物理 + h + s
average = total/6
print('平均分：', average ,'总分：',total)
