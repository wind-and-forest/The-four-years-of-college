'''
使用input() 随便输入一串数字，判断其中是否有‘8’，有几个

'''
string = input('随便输入一串数字：')
if '8' in string :
    print('含有8')
    print('8的数量有',string.count('8'),'个')
else:
    print('不含8')

