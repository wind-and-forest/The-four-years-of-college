'''
  目的：判断闰年
  标准：如果该年份可以被400整除，则是闰年，如果不是，
        则继续判断如果不能被100整除，而且能被4整除，
        则是闰年

'''
year = int(input('请输入年份：'))
if year % 400 == 0 :
    print(year ,'年', '是闰年')
elif year % 100 != 0 and year % 4 ==0 :
    print(year,'年','闰年')
else :
    print(year ,'年','不是闰年')
