# # 数据容器-list 有序，可重复，可以修改
# """
# name_list = ['自由','财富','快乐','健康']
# print(name_list)
# print(type(name_list))
# my_list =[[1,2,3],[3,4,5]] #列表嵌套
# #列表的下标索引从0 开始
# print(my_list[0])
# print(my_list[1])
# print(my_list[-1])
# print(my_list[-2])
# print(my_list[1][1])
#
# """
#
# # 列表的查询功能
# """
# 方法和函数的区别
# 函数直接通过函数名去调用
# 方法需要创建一个对象 通过对象去调用
#
# def add(x,y):
#     return x + y
#
# class Student:
#
#     def add(self,x,y):
#         return x + y
#
# #函数的调用
# num = add(1,2)
#
# #方法的调用
# student = Student()
# num1 = student.add(1,2)
# print( num,num1)
#
# """
#
# #列表的查询
# name_list = ['自由','财富','快乐','健康']
# #查询元素列表内的下标索引
# index = name_list.index("自由")
# print(f"自由在列表中的下标索引值为：{index}")
# #修改特定下标的索引的值
# name_list[2] = "幸福"
# print(name_list)
# #在列表中的特定位置插入元素
# name_list.insert(1,"快乐")
# print(name_list)
# #在列表末尾追加新元素
# name_list.append("长寿")#append 追加
# print(name_list)
# #在列表末尾追加一批元素
# new_list = ['幸运','好运']
# name_list.extend(new_list)# extend 扩展
# print(name_list)
# #删除指定下标索引的元素
# del name_list[7]
# print(name_list)
# new1_list = [1,2,3,4,5]
# element = new1_list.pop(2)
# print(new1_list)
# #删除某元素在列表中的第一个匹配项
# new1_list = [1,4,2,3,4,5]
# new1_list.remove(4)
# print(new1_list)
# #清空列表
# new1_list = [1,4,2,3,4,5]
# new1_list.clear()
# print(new1_list)
# #统计列表内某元素的数量
# new1_list = [1,4,2,3,4,5]
# count = new1_list.count(4)
# print(f"列表中总共有：{count}个\"4\"元素")
# #统计列表中全部的元素数量
# count = len(name_list)
# print(f"列表中总共有：{count}个元素")

#练习
# age = [21,25,21,23,22,20]
# age.append(31)
# new_age = [29,33,30]
# age.extend(new_age)
# print(age)
# element1 = age.pop(0)
# print(f"取出的元素为：{element1},取出后的列表还有{age}")
# element2 = age.pop(-1)
# print(f"取出的最后一个元素为：{element2},取出后的列表还有{age}")
# index1 = age.index(31)
# print(f"31的下标为{index1}")

# #列表的遍历
# name_list = ['自由', '财富', '快乐', '健康']
# def index_list1():
#     """
#     :遍历列表元素
#     :return:None
#     """
#     index = 0
#     while index < len(name_list):
#           element = name_list[index]
#           print(f"当前查到的元素为：{element}")
#           index += 1
#
# def index_list2():
#     """
#     :遍历列表元素
#     :return:None
#     """
#     index = 0
#     for index in name_list:
#           print(f"当前查到的元素为：{index}")
#
#
# index_list1()
# index_list2()

first_list = [1,2,3,4,5,6,7,8,9,10]
new_list = []
def list_for():
    for x in first_list:
        if x%2 == 0:
            new_list.append(x)

first_list1 = [1,2,3,4,5,6,7,8,9,10]
new_list1 = []
def list_while():
    index = 0
    while index < len(first_list1):
        element = first_list1[index]
        if element%2 == 0:
            new_list1.append(element)
        index +=1
list_for()
print(new_list)
list_while()
print(new_list1)