#练习1：返回三个数中最大的
def biggest(a,b,c):
    """返回三个数中最大的"""
    return max(a,b,c)
#练习2：返回任意两数之间的最小差值
def least_difference(a,b,c):
    """返回任意两数之间的最小差值"""
    diff1 = abs(a-b)
    diff2 = abs(a-c)
    diff3 = abs(b-c)
    return min(diff1,diff2,diff3)
#练习3：默认参数，默认计算平方
def power(base,exponent=2):
    """默认返回base的平方"""
    return base ** exponent
#练习4:函数作为参数
def mod_3(x):
    """返回x除以3的余数"""
    return x % 3
#练习5：无返回值函数+查看None
def only_print(a,b):
    """只打印和,不return"""
    print(a+b)
#测试输出
print(biggest(3,9,5))
print(least_difference(1,10,100))
print(power(5))
print(power(2,3))
print(max(10,8,13,key=mod_3))
print(only_print(2,3))