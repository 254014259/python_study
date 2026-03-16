import random
#while 循环
"""
while 条件：
      事件
"""
"""
i = 1
while i <= 100 :
    print("我会发财")
    print("很快就会来 财富+%d" %i )
    i +=1

#累加
i = 1
x = 0
while i <= 100:
    x += i
    i += 1
print("1到100累加最后结果等于：%d" %x)
print(f"1-100的和：{x}")

num = random.randint(1,100)
print(f"num 等于：{num}")
flag = False
i = 1
while flag == False:
      a = int(input("请输入你猜测的数字"))
      if num == a:
          flag = True
          print("恭喜你在第 %d 次猜中了它" %i)
      else:
          if a > num:
              print("你猜大了")
          else:
              print("你猜小了")
      i += 1
     
# while  嵌套
# print ("", end = "")输出不换行
# print ( "XXX \t XXX ")制表符 文字对齐

i = 1
while i <= 9:
    j = 1
    while j <= i:
        print(f"{j} * {i} = {i * j}\t", end ="")
        j += 1
    print("")
    i += 1
    
 
      """
# for 循环

# name =  "我会拥有财富"
# for x（临时变量） in name:
# 临时变量只能在循环内部使用
#     print(x,end="")
# print()
# sum = 0
# Str = "aaaaaawertyjhbvcdfga"
# for x in Str:
#     if x == "a":
#         sum += 1
# print(f"a有 ：{sum} 个")

"""
range 
range(num1,num2)
获取一个num1开始，到num2 结束的数字序列，不包含num2 本身
range(num1,num2,step)
step 为步长，默认为1
"""

i = 1
for i in range(1,10):
    for j in range(1, i+1):
        print(f"{j} * {i} = {j*i}\t",end="")
    print()

# continue 直接结束当前循环 break 结束整个循环
"""
综合练习
import random
YE = 10000
for x in range(1,21):
    jx = random.randint(1,10)
    if jx >= 5:
        print(f"员工编号:{x},你的绩效为{jx}满足要求即将发放工资")
        if YE >= 1000:
            YE -= 1000
            print(f"员工编号:{x}，工资已发放，公司账户余额为{YE}")
        else:
            print("很抱歉，工资余额不足，工资未发放成功")
            break
    else:
        print(f"抱歉员工编号为：{x},你的绩效为{jx},不满足要求，不予发放工资")


"""










