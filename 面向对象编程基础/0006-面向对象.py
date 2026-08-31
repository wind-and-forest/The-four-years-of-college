#!/usr/bin/env python
# _*_ coding:utf-8 _*_
# @Time     : 2026/8/31 下午4:01
# @Author   : 陈李
# @File     :0006-面向对象.py
# @software :PyCharm

"""
content
·类与对象
·实例方法
·魔法方法
·实例属性与类属性
·案例

对象可以理解为现实世界具体的一个事物
这个事物包含特征（属性）和相应的功能

类描述的是一组相同属性和特征的方法的模板
而
对象是类的具体实现，是基于类创造的对象

"""

# 1. 定义类时，类名的命名规范？
# · 大驼峰命名发，中间不使用_而是以首字母大写区分
# 2. 定义类时，__init__方法的作用？self参数的使用？
# __init__ 方法初始化对象，创建对象相应的初始模板，而不用在后面定义对象的时候动态添加相应的属性，也就是提供一个模板问题填入得到同类的属性
# self参数表示初始化的对象，在使用的时候作为形式对象方便添加初始化方法或者属性

"""
class ClassFruit:
    def __init__(self, c_color, c_price, c_taste):
        self.color = c_color
        self.price = c_price
        self.taste = c_taste
    print("C1类初始化完毕")


apple = ClassFruit("red", "1.5$", "GOOD")
print(apple.__dict__)
"""
# 对于实例方法的定义也需要添加self，这个self表示，当前的对象。


class ClassFruit:
    def __init__(self, c_color, c_price, c_taste, c_num, c_name):
        self.color = c_color
        self.price = c_price
        self.taste = c_taste
        self.num = c_num
        self.name = c_name
        print("C1类初始化完毕")

    def total_price(self):  # 除了self以外可以规定，其他的对象像self一样当作另一个参数
        return self.price*self.num

    def statement(self):
        print(f"这个是{self.name}，颜色是{self.color}，价格是{self.price}$，尝起来{self.taste}，你买了{self.num}个，总价是{self.total_price()}$")

    def __str__(self):
        return f"{self.num}-{self.color}-{self.price}-{self.name}-{self.total_price()}"

    def __eq__(self, others):
        return self.name == others.name and self.color == others.color and self.price == others.price


apple1 = ClassFruit("red", 1.5, "GOOD", 6, "apple")
apple1.total_price()
apple1.statement()

# 魔法方法
# Python中提供的__xxx__形式的特殊方法，是直接作用于对象间的方法
# 魔法方法无需手动调用，Python会在何时的时机自动调用
# 对象的输出得到的是这个对象的地址而非值
# 要想的到对象之间的比较，那么需要用魔法方法规定比较的意义是什么以及，对象的意义是什么
"""
对象常用的魔法方法有
__init__() 规定对象的初始化属性
__eq__() 规定对象之间的=关系
__str__() 规定对象的内容，文字解释
__lt__() 小于关系
__le__() 小于或等于关系
__gt__() 大于关系
__ge__() 大于或等于关系
"""
apple2 = ClassFruit("red", 1.5, "GOOD", 6, "apple")
print(apple1 == apple2)
print(apple1)

# 实例属性与类属性
# ·实例属性属于每一个具体对象的属性，每个对象都是独立的。
# ·类属性是属于类本身的属性，是所有对象共享的数据或者配置。
# ·对于同一对象中，调用同命类属性和实例属性时，会优先调用实例属性。

"""
class ClassFruit:
    class_C = fruit  # 类属性
    class_general_point = "Can eat it."  # 类属性
    
    
    def __init__(self, c_color, c_price, c_taste, c_num, c_name):
        self.color = c_color # 实例属性
        self.price = c_price
        self.taste = c_taste
        self.num = c_num
        self.name = c_name
        print("C1类初始化完毕")

    def total_price(self):  # 除了self以外可以规定，其他的对象像self一样当作另一个参数
        return self.price*self.num

    def statement(self):
        print(f"这个是{self.name}，颜色是{self.color}，价格是{self.price}$，尝起来{self.taste}，你买了{self.num}个，总价是{self.total_price()}$")

    def __str__(self):
        return f"{self.num}-{self.color}-{self.price}-{self.name}-{self.total_price()}"

    def __eq__(self, others):
        return self.name == others.name and self.color == others.color and self.price == others.price

"""