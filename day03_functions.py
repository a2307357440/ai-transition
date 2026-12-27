#1.圆面积函数
def circle_area(radius):
    """返回半径为radius的圆面积"""
    pi = 3.14159
    return pi * radius ** 2

#2.三个数的平均分
def average_score(a,b,c):
    """返回三个分数的平均分"""
    return (a+b+c)/3

#3.物理：动能公式
def kinetic_energy(mass,velocity):
    """返回动能：0.5*m*v^2"""
    return 0.5 * mass * velocity ** 2

#调用函数
print(circle_area(3))
print(average_score(80,90,100))
print(kinetic_energy(2,3))

def add_print(a,b):
    print(a+b)

def add_return(a,b):
    return a+b
result1 = add_print(2,3)
result2 = add_return(2,3)
print("result1:",result1)
print("result2:",result2)
def test_func(x):
    print(x)
test_func(10)
#4.默认参数
def greet(who="同学"):
    """打印问候语"""
    print("你好",who)
#5.没有return的函数
def no_return(a,b):
    """只计算不返回，调用结果应为none"""
    a+b
#6.函数作为参数
def mod_5(x):
    """返回x除以5的余数"""
    return x % 5
#调用测试
greet()#你好，同学
greet("老师")#你好，老师
print(no_return(1,2))#None
print(max(100,51,14,key=mod_5))#14
#查看帮助
help(round)