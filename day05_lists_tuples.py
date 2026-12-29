#1.创建列表
primes = [2,3,5,7] #primes=质数；列表用方括号
planets = [
    'Mercury','Venus','Earth','Mars',
    'Jupiter','Saturn','Uranus','Nepptune'
]
#索引：从0开始，负数从末尾
print(planets[0])
print(planets[1])
print(planets[-1])
print(planets[-2])
#3.切片:含头不含尾
print(planets[0:3])
print(planets[:3])
print(planets[3:])
print(planets[1:-1])
print(planets[-3:])
#4.修改列表
planets[3]='Malacandra'
print(planets[3])
planets[:3]=['Mur','Vee','Ur']
print(planets[:3])
planets[:4]=['Mercury','Venus','Earth','Mars']
#5.列表函数
print(len(planets))
print(sorted(planets))
print(sum(primes))
print(max(primes))
print(min(primes))
#6.列表方法
planets.append('Pluto')
print(planets[-1])
last=planets.pop()
print(last)
print(planets[-1])
print(planets.index('Earth'))
print('Earth' in planets)
print('Pluto' in planets)
#7.对象，方法，属性
x=12
print(x.imag)
c=12+3j
print(c.imag)
print(x.bit_length())
#8.元组：不可修改
t = (1,2,3)
t2 = 1,2,3
print(t,t2)
#t[0]=100 #取消注释会报TypeError:元组不可改
#9.多返回值与拆包
x=0.125
print(x.as_integer_ratio())
numerator,denominator=x.as_integer_ratio()
print(numerator/denominator)
#10.交换变量
a=1
b=0
a,b=b,a
print(a,b)