
# str1 = "我会发财"
# str2 = "我会实现财富自由"
# str3 = "我会幸福快乐，自由"
#
# count = 0
# for x in str3:
#     count += 1
# print(f"str1 字符串的长度为{count}")
#
# # 函数定义
# def str_len(data):
#     count = 0
#     for x in data:
#         count += 1
#     print(f"str1 字符串的长度为{count}")
#
# str_len(str1)
# str_len(str2)
# str_len(str3)str1 = "我会发财"
# str2 = "我会实现财富自由"
# str3 = "我会幸福快乐，自由"
#
# count = 0
# for x in str3:
#     count += 1
# print(f"str1 字符串的长度为{count}")
#
# # 函数定义
# def str_len(data):
#     count = 0
#     for x in data:
#         count += 1
#     print(f"str1 字符串的长度为{count}")
#
# str_len(str1)
# str_len(str2)
# str_len(str3)


# 在局部修改全局变量

# a = 100
# def test_1():
#     print(f"全局变量是{a}")
# def test_2():
#     global a # 之后调用的全局变量都变成此数
#     a = 500
#     print(f"改变之后的变量是{a}")
#
#
# test_2()
# test_1()
# print("全局变量",a)


# 综合练习，ATM取款
ye = 0
def into():
    a = int(input("请输入你要存入的金额"))
    global ye
    ye = ye + a
    print("存入成功，你当前的余额为：",ye)

def out():
    a = int(input("请输入你要取出的金额"))
    global ye
    if a > ye:
        print("不好意思，你的余额不足")

    else:
        ye = ye - a
        print("取款成功，你当前余额为",ye)

def check():
    print("你当前的余额为：",ye)

def finsh():
    print("退出成功，期待下次见面")

print("欢迎来到我们的银行，请输入你要办理的业务")

while True:
    x = int(input("查询余额 [输入1] \t存款[输入2]\t 取款[输入3]\t 退出[输入4]\t:"))
    if x == 1:
        check()
    elif x == 2:
        into()
    elif x == 3:
        out()
    elif x == 4:
        finsh()
        break
    else:
        print("输入错误请重新输入")





