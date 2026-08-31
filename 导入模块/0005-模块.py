#!/usr/bin/env python
# _*_ coding:utf-8 _*_
# @Time     : 2026/8/28 下午4:48
# @Author   : 陈李
# @File     :0005-模块.py
# @software :PyCharm

"""
为此 Python 提供了一个办法，把这些定义存放在文件中，为一些脚本或者交互式的解释器实例使用，这个文件被称为模块。

Python 中的模块（Module）是一个包含 Python 定义和语句的文件，文件名就是模块名加上 .py 后缀。

模块可以包含函数、类、变量以及可执行的代码。通过模块，我们可以将代码组织成可重用的单元，便于管理和维护。

模块的作用
代码复用：将常用的功能封装到模块中，可以在多个程序中重复使用。
命名空间管理：模块可以避免命名冲突，不同模块中的同名函数或变量不会互相干扰。
代码组织：将代码按功能划分到不同的模块中，使程序结构更清晰。

content
· 导入模块
· 自定义模块
· 软件包（package）

当我们使用 import 语句的时候，Python 解释器是怎样找到对应的文件的呢？

这就涉及到 Python 的搜索路径，搜索路径是由一系列目录名组成的，Python 解释器就依次从这些目录中去寻找所引入的模块。

模块的搜索路径
当导入一个模块时，Python 会按照以下顺序查找模块：

当前目录。

环境变量 PYTHONPATH 指定的目录。

Python 标准库目录。

.pth 文件中指定的目录。
导入方式
import modname
import modname as other_name
from  modname import fun_name
from modname import fun_name as other_name
from modname import * 导入所有功能

"""

# import random  # This is a python_init_mod
# for i in range(100):
#     print(random.randint(1, 100))
#


# 启用别名
# from random import randint as r_int
# for i in range(100):
#     print(r_int(1, 100))  # 注意此处不用模块名来引导功能名，直接调用功能

import mod
mod.select(4, 9)
t = mod.exchange(9, 10)
print(t)
# 常量（不会发生变化的数据 ； 常量的名称为全部大写）
PI = 3.1415926
Name = "呓语风寒"
# import 导入的内容相当于复制一份在这里

# 测试函数
# __name__ ：Python中的内置变量,表示当前模块的名字,
# （直接运行__name__的值，为”__main__“）；当模块被导入时，__name__的值就是模块名
# 这样就可以获得相关值，利用if来判定是否是在主体中使用
# main if __name__ == '__main__':如此
# 所以要明确所引用的模块是纯功能模块还是包括变量的模块

# 对于 from 模块 import *而言
# 需要定义__all__变量有没有指定想定的功能名
print(__name__)

"""
什么是包(Package)？
我们通常不会把所有的文件都存储在同一个地方。我们使用一个组织良好的目录层次结构，
以方便访问。相似的文件保存在同一目录中，例如，我们可以将所有歌曲保留在“music”目录中。
与此类似，Python具有用于目录的软件包和用于文件的模块。随着我们的应用程序规模越来越大，
带有许多模块，我们将相似的模块放在一个包中，而将不同的模块放在不同的包中。这使项目（程序）易于管理且概念清晰。
类似地，由于目录可以包含子目录和文件，因此Python程序包可以具有子程序包和模块。
目录必须包含一个名为 #__init__.py# 的文件，Python才能将其视为一个包。
该文件可以保留为空，但是我们通常将该程序包的初始化代码放入此文件中。
"""
"""
导入形式
import 包名.模块名
from 包名 import 模块名
from 包名 import *
from 包名.模块名 import * 这是在文件当前文件夹查找包
要用绝对路径来查找内容，也就是从最初级夹内查找内容
"""
"""
包中必须要有__init__.py文件
在此文件中要写一下__all__ = []写出相关的模块
如果不加这个，那么对应的就会发生查询未知的错误 * 对应__all__
所以还是直接import比较好，不会发生命名重合的问题
在这个文件中可以对包进行描述，解析等。
"""