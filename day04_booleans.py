#1.布尔值
x=True
print(x)
print(type(x))
#2.比较运算
print(3==3)  #True
print(3!=4)  #True
print(2<5)  #True
print(5>=6)  #False
print(3.0==3)  #True
print('3'==3)  #False
#3.判断能否竞选总统
def can_run_for_president(age):
    """返回给定年龄能否精选美国总统"""
    return age>=35
print("19岁能竞选吗?",can_run_for_president(19)) #False
print("45岁能竞选吗?",can_run_for_president(45)) #True
#4.结合公民身份
def can_run_for_president_v2(age,is_natural_born_citizen):
    """出生公民且至少35岁才能竞选总统"""
    return age>=35 and is_natural_born_citizen
print(can_run_for_president_v2(19,True)) #False
print(can_run_for_president_v2(55,False)) #False
print(can_run_for_president_v2(55,True)) #True
#5.判断奇数
def is_odd(n):
    """返回n是否是奇数"""
    return n%2==1
print(is_odd(100)) #False
print(is_odd(-1)) #True
#6.and/or优先级
print(True or True and False) #True
print(True or (True and False)) #True
#7.物理场景：判断物块是否需要额外受力分析（示例条件）
def need_extra_force(mass,friction_coeff,applied_force):
    """如果施加力小于最大静摩擦力近似值，则需要额外分析"""
    max_friction = friction_coeff*mass*9.8
    return applied_force < max_friction and mass>0
print(need_extra_force(2,0.5,5)) #True
print(need_extra_force(2,0.5,20)) #False
#8.条件判断：成绩等级
def grade_level(score):
    """根据分数返回等级"""
    if score >= 90:
        return "优秀"
    elif score >=75:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"
print(grade_level(95)) #优秀
print(grade_level(80)) #良好
print(grade_level(60)) #及格
print(grade_level(40)) #不及格
#9.bool 转换与真假值
print(bool(1)) #True
print(bool(0)) #False
print(bool("asf")) #True
print(bool("")) #False
#10.if 中用非布尔值
if 0:
    print("不会打印")
elif "spam":
    print("spam") #会打印