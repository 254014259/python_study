# 基础学习第一天
"""
type() 查询字符类型
"""
print(type("hello"))
print(type(666))
print(type(12.33))

int_type=type(666)
print(int_type)
print("----------")

"""
数据类型的转换
int(x) float(x) str(x)
"""
num_str=str(11)
print(type(num_str))
"""
标识符命名
"""

"""
运算符：
//  取整除   
% 取余
**指数

+=  -=  *=  /= %=  **= //=
"""
print("11//2=",11//2)
print("11 % 2 =",11 % 2)
print("2 ** 2 = ", 2 ** 2)

print("-----")

num = 1
num += 1 # num = num + 1
print("num += 1 :" , num)

num -= 1 # num = num + 1
print("num -= 1 :" , num)

num *= 4 # num = num + 1
print("num *= 4 :" , num)

num /= 2 # num = num + 1
print("num /= 2 : " , num)

num %= 4 # num = num + 1
print("num %= 4 :" , num)

num **= 4 # num = num + 1
print("num **= 4 :" , num)

num //= 4 # num = num + 1
print("num //= 4 :" , num)


# 用转移字符 \ 解除引号的作用
# 字符串拼接用 + 号拼接
name="\"发财"
print(name)

#字符串格式化 用于拼接  占位符 %s  %d  %f
num1 = 12
num2 = 32
print("123: %s %s" %(num1,num2))

# 数字精度控制  eg: %5.2f  则表示浮点数，整数部分宽度为五，小数点后两位
num=11.214123
print("数字显示为：%5.2f " % num)

#字符串格式化 --快速写法 f"内容{变量}
name ="daihaolin"
rich ="发财"

print(f"我是{name},我即将会{rich},且没有任何副作用，且正规途径得来")

#字符串格式化-表达式的格式化
print( "直接格式化 %d " %(1+1))

# 数据输入 input

name =input("请输入你想输入的")
print("刚刚输入的字符是 ： " , name)













