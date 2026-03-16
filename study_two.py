import random
#布尔类型 真假 == != >  <  <= >=
result = 10 > 5
print(f"10 > 5 是: {result}, 类型是：{type(result)}" )

"""
判断语句 
 if  判断条件：
     成立时要执行的语句
"""

# age = int(input("请输入年龄"))
# print(f"我现在已经{age}")
# if age >= 18:
#     print("我即将要实现财富自由了")
# print ("平安 ，幸福")

"""
if else 语句 
if 条件：
     事件1
     事件2
else：
     事件3
     事件4
   
"""
# age = int(input("请输入年龄"))
# print(f"我现在已经{age}")
# if age >= 18:
#     print("我即将要实现财富自由了")
# else:
#     print("你还没有成年要好好读书")

"""
elif 循环
"""

# if int(input("请输入身高：")) < 120 :
#     print ("身高小于120，免费")
# elif int(input("请输入你的VIP等级：")) > 3:
#     print("vip大于3级免费")
# elif int(input("请输入今日星期几：")) == 1:
#     print("今天星期一免费")
# else:
#     print("你两个条件都不满足，需要付费")

# 循环的嵌套


"""
练习
定义一个输入，通过三次判断来猜数字
案例要求
1.随机生成一个数字
2.三次机会
3.每次猜不中，会提示大了或小了
"""
num = random.randint(1,10)
print(num)
a = int(input("请输入你第一次猜测的数字："))
if  a == num:
    print("恭喜你第一次就猜对了")
elif a > num :
    print("你猜大了")
    b=int(input("请重新才一次"))
    if b == num:
        print("恭喜你在第二次猜对了")
    elif b > num:
        print("你猜大了")
        c=int(input("请重新猜一次"))
        if c == num:
            print("恭喜你在第三次猜对")
        elif c > num:
            print("你猜大了,你三次机会用完了哟！ 挑战失败")
        else:
            print("你猜小了,你三次机会用完了哟！ 挑战失败")

    else:
        print("你猜小了")
        c = int(input("请重新才一次"))
        if c == num:
            print("恭喜你在第三次猜对")
        elif c > num:
            print("你猜大了,你三次机会用完了哟！ 挑战失败")
        else:
            print("你猜小了,你三次机会用完了哟！ 挑战失败")

else:
    print("你猜小了")
    b = int(input("请重新才一次"))
    if b == num:
        print("恭喜你在第二次猜对了")
    elif b > num:
        print("你猜大了")
        c=int(input("请重新才一次"))
        if c == num:
            print("恭喜你在第三次猜对")
        elif c > num:
            print("你猜大了,你三次机会用完了哟！ 挑战失败")
        else:
            print("你猜小了,你三次机会用完了哟！ 挑战失败")
    else:
        print("你猜小了")
        c = int(input("请重新才一次"))
        if c == num:
            print("恭喜你在第三次猜对")
        elif c > num:
            print("你猜大了,你三次机会用完了哟！ 挑战失败")
        else:
            print("你猜小了,你三次机会用完了哟！ 挑战失败")

