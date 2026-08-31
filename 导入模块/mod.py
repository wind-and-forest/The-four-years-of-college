#!/usr/bin/env python
# _*_ coding:utf-8 _*_
# @Time     : 2026/8/28 下午5:15
# @Author   : 陈李
# @File     :mod.py
# @software :PyCharm

__all__ = ["select", "exchange"] # 如果此处没有相应的函数名那么这个函数，对与from 模块 import *是不会引用的
def select(a: int, b: int):
    """
    在两个数中选择一个大的的数
    :param a: 数据对象
    :param b: 数据对象
    :return: None
    """
    if a > b:
        print(a)
    else:
        print(b)
def exchange(a: int, b: int):
    """
    Provide a binary tuple, and the numbers in the tuple should be
    arranged in ascending order.
    :param a: 数据1
    :param b: 数据2
    :return:a tuple
    """
    if a > b:
        return (a, b)
    else:
        return (b, a)

c = 1
d = 1
if __name__ == '__main__':
    print(c, d)

