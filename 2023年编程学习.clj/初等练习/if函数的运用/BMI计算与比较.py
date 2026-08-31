'''
  BMI计算比较（公式为：体重kg/身高**2m）
  正常范围为（185—23.9）

'''
G = float(input('请输入体重kg：'))
H = float(input('请输入身高m：'))
BMI = G/(H**2)
if 18.5 > BMI and BMI<23.9 :
    print('正常')
elif  BMI > 23.9 :
    print('过重')
else :
    print('过瘦')
