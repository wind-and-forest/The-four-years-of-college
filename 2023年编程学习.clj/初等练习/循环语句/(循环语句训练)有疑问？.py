'''
打印从1到100的整数，遇到3或5的倍数时跳过
'''

# for循环
for x in range(1,100,1):
    if x % 3 == 0:
        continue
    if x % 5 == 0:    # 此处可以用 or
        continue
    print(x)

# while循环
'''
(有疑问)
x = range(1,100,1)
while x % 3 == 0 or x % 5 == 0:
        continue
        print(int(x))
'''
