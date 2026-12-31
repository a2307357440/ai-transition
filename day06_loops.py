#1.for 遍历列表
planets = ['Mercury','Venus','Earth','Mars','Jupiter','Saturn','Uranus','Neptune']
for planet in planets:
    print(planet,end='')
print()
#2.for 遍历元组：求乘积
multiplicands = (2,2,2,3,3,5)
product=1
for mult in multiplicands:
    product = product * mult
print(product)
#3.for 遍历字符串：找出大写字母
s = 'steaganograpHy is the practicE of conceaLing a file,message,image,or video within another fiLe,message,image,Or video'
for char in s:
    if char.isupper():
        print(char,end='')
print()
#4.range（）：重复五次
for i in range(5):
    print("Doing important work.i=",i)
#5.while 循环
i=0
while i<10:
    print(i,end='')
    i+=1
print()
#6.列表推导式：平方
squares = [n**2 for n in range(10)]
print(squares)
#7.列表推导式+if 过滤：名字长度<6的行星
short_planets = [planet for planet in planets if len(planet)<6]
print(short_planets)
#8.列表推导式+变换
loud_short_planets = [planet.upper()+'!' for planet in planets if len(planet)<6]
print(loud_short_planets)
#9.统计负数个数：三种写法
def count_negative_loop(nums):
    """用普通 for 循环统计负数个数"""
    n_negative = 0
    for num in nums:
        if num<0:
            n_negative=n_negative+1
    return n_negative
def count_negative_comp(nums):
    """用列表推导式统计负数个数"""
    return len([num for num in nums if num<0])
def count_negative_sum(nums):
    """用布尔求和统计负数个数:True=1,Flase=0"""
    return sum([num < 0 for num in nums])
nums=[5,-1,-2,0,3]
print(count_negative_loop(nums))
print(count_negative_comp(nums))
print(count_negative_sum(nums))
