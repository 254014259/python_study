#f返回多个返回值
def test_return():
    return 1,2,3

x,y,z =test_return()
print(x)
print(y)
print(z)


# 多种传参
#位置参数
#关键字参数
def user_info(name,age,gender):
    print(f"姓名是：{name},年龄是{age},性别是{gender}")

#w位置参数
user_info('小明','18','男')

#关键字参数
user_info(name='小代',age=18,gender='男')

#缺省值，缺省默认值在最后，若传参可以覆盖缺省值
def user_info1(name,age,gender='男'):
    print(f"姓名是：{name},年龄是{age},性别是{gender}")

user_info1(name='小代',age=18,gender='男')

#不定长参数
#位置不定长：形式参数会作为元组的存在，接受不定长数量的参数传入 一个*
def user_info3(*args):
    print(f"args参数的类型是：{type(args)},内容是{args} ")

user_info3(1,2,3,'小呆','男孩')

#关键字不定长 形式参数作为字典的存在，接受不定长数量的参数传入 两个*
def user_info3(**kwargs):
    print(f"args参数的类型是：{type(kwargs)},内容是{kwargs} ")
user_info3(age=1,name='小呆',gender='男孩')

#匿名函数
