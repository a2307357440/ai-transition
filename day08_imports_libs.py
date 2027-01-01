# 1. 导入标准库 math
import math # import=导入；math=数学模块
print(type(math)) # type=类型 -> <class 'module'> 模块类型
print(dir(math)) # dir=列出模块里的名字（输出很长，正常）
print(math.pi) # pi=圆周率 -> 3.141592653589793
print(math.log(32, 2))  # log=对数；32 以 2 为底 -> 5.0
print(math.sqrt(9)) # sqrt=平方根 -> 3.0
help(math.log)  # help=查看帮助；查 log 函数说明
# help(math) # 查看整个 math 模块（输出极长，可注释掉）
#2. 别名 import ... as ...
import math as mt # as=作为；mt 是别名 alias
print(mt.pi) # 通过别名访问 -> 3.141592653589793
# 以后常见：
# import numpy as np
# import pandas as pd
# 3. from ... import 具体名字 
from math import log, pi # 只导入需要的东西，避免冲突
print(pi, log(32, 2)) # 不用写 math. 前缀
# from math import *  # 星号导入风险大，不推荐
# print(pi, log(32, 2))
#4. 陌生对象三件套：type / dir / help
s = "hello"
print(type(s)) # <class 'str'> 字符串类型
print(dir(s)[:10]) # 看前10个可用名字（方法/属性）
print(s.upper()) # upper=转大写 -> HELLO
help(s.upper) # 查看 upper 方法说明
#5. numpy 数组与运算符重载
try:
    import numpy # numpy 数值计算库
    print("numpy version:", numpy.__version__)
    # 用列表 + 10 会报错：列表只能和列表拼接
    # print([3, 4, 1] + 10) # TypeError: can only concatenate list
    # numpy 数组 + 10：每个元素都加 10（element-wise 逐元素）
    arr = numpy.array([3, 4, 1, 2])
    print(arr + 10) # [13 14 11 12]
    print(arr <= 3) # 逐元素比较 -> [ True False  True  True]
    # 二维数组索引
    xlist = [[1, 2, 3], [2, 4, 6]]
    x = numpy.asarray(xlist) # asarray=转成数组
    print(x[1, -1]) # 第二行最后一个 -> 6
    # print(xlist[1, -1]) # 嵌套列表这样索引会 TypeError
    # 子模块 numpy.random
    print(type(numpy.random)) # <class 'module'> 子模块也是模块
    rolls = numpy.random.randint(low=1, high=6, size=10) # 随机整数数组
    print(rolls)
    print(rolls.mean()) # mean=平均值
    print(rolls.tolist()) # tolist=数组转回 Python 列表
    print(rolls.ravel()) # ravel=展平（一维数组本身不变）
except ImportError:
    print("未安装 numpy,跳过数组部分。可运行: py -m pip install numpy")
#6. 双下划线方法：__contains__
print(dir(list)[:8]) # 列表里一堆 __xx__ 特殊方法
print(2 in [1, 2, 3]) # True
# 等价于幕后调用：
print([1, 2, 3].__contains__(2)) # True
# 例如 list 的 __add__ 对应 +
print([1, 2].__add__([3, 4])) # [1, 2, 3, 4]