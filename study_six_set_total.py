# # 集合自带去重的功能，集合是无序的不支持下标索引
# my_set = {'自由','财富','快乐','健康','自由','财富','快乐','健康'}
# print(my_set)
#
# #添加新元素
# my_set.add("好运")
# print(f"my_set添加元素后是：{my_set}")
#
# #移除元素
# my_set.remove("好运")
# print(f"my_set移除元素后是：{my_set}")
# #随机取出一个元素
# my_set = {'自由','财富','快乐','健康','自由','财富','快乐','健康'}
# element = my_set.pop()
# print(f"my_set取出元素后是：{my_set},取出的元素是{element}")
# # 清空集合
# my_set1 = {1,2,3,5,5,6,}
# my_set1.clear()
# print(my_set1)
# # 取两个集合的差集
# set1 ={1,2,3,5,6}
# set2 ={1,2,5,6,7,8}
# set3 =set1.difference(set2)
# print(f"新集合为{set3},原来的集合为{set2},{set1}")
#
# #消除两个集合的差集只消除集合1的元素，集合2不变
# set1 ={1,2,3,5,6}
# set2 ={1,2,5,6,7,8}
# set3 =set1.difference_update(set2)
# print(f"新集合为{set3},原来的集合为{set2},{set1}")
#
# # 2个集合合并
# set1 ={1,2,3,5,6}
# set2 ={1,2,5,6,7,8}
# set3 = set1.union(set2)
# print(f"新集合为{set3},原来的集合为{set2},{set1}")
# # 统计集合元素数据量
# set1 ={1,2,3,5,6}
# set2 ={1,2,5,6,7,8}
# set3 = set1.union(set2)
# num =len(set3)
# print(f"新集合为{set3},长度为{num}")
# #集合遍历
# set1 ={1,2,3,5,6}
# set2 ={1,2,5,6,7,8}
# set3 = set1.union(set2)
# for element1 in set3:
#     print(f"列表中有{element1}")
#
#
# #字典 dict 键不允许重复
# dict1 = {1:'快乐', 2:'好运', 3:'健康', 4:'自由', 5:'财富'}
# result = dict1[1]
# print(f"1的值为{result}")
# #字典嵌套 dict
# dict1 = {
#     1:{
#         1:'快乐',
#         2:'很快乐',
#         3:'非常快乐'
#          },
#     2:{
#         1:'好运',
#         2:'很幸运',
#         3:'非常幸运'
#          },
#     3:'健康', 4:'自由', 5:'财富'}
# result = dict1[1][3]
# print(f"1的值为{result}")
#
# #新增元素
# dict1 = {1:'快乐', 2:'好运', 3:'健康', 4:'自由', 5:'财富'}
# dict1[6] = '积极'
# print(f"新增元素后{dict1}")
# #更新元素
# dict1[6] = '正能量'
# print(f"新增元素后{dict1}")
# #元素删除
# element1 = dict1.pop(6)
# print(f"移除元素后{dict1}，移除的元素为{element1}")
#
# #清空字典
# dict1 = {1:'快乐', 2:'好运', 3:'健康', 4:'自由', 5:'财富'}
# dict1.clear()
# print(f"清空元素后{dict1}")
#
# #获取全部的key
# dict1 = {1:'快乐', 2:'好运', 3:'健康', 4:'自由', 5:'财富'}
# keys = dict1.keys()
# print(f"全部的key{keys}")
#
# #字典遍历
# for key in keys:
#     print(f"字典的key是：{key},对应的值为{dict1[key]}")
# #元素数量
# num =len(dict1)
# print(f"字典的长度为{num}")
from tarfile import TruncatedHeaderError

#练习
people_info = {
                "代浩淋":{
                      "部门":"测试",
                      "工资":8000,
                      "级别":10},
                "熊妮":{
                      "部门":"前端",
                      "工资":8000,
                      "级别":8},
                "谢沁玲":{
                      "部门":"商务",
                      "工资":4000,
                      "级别":5},
                "大哥":{
                      "部门":"销售",
                      "工资":4000,
                      "级别":3},
                }

keys = people_info.keys()
for key in keys:
    if people_info[key]["级别"] >5 :
       people_info[key]["工资"] += 1000
print(people_info)

#通用排序 排序后都变成列表
dict1 = {4:'快乐', 1:'好运', 6:'健康', 2:'自由', 3:'财富'}
print(f"字典对象的排序结果{sorted(dict1)}")
print(f"字典对象的排序结果{sorted(dict1,reverse=True)}")
#总结
"""
是否支持下标索引
 1.支持：列表，元组，字符串
 2.不支持：集合，字典
 
 是否支持重复元素：
 1.支持：列表，元组，字符串
 2.不支持：集合，字典
 
 是否支持修改
1.支持： 列表，集合，字典
2.不支持：元组，字符串
A
列表： 一批数据，可修改，可重复
元组：一批数据，不可修改，可重复
字符串：一串字符
集合：一批数据，去重
字典：一批数据，通过键值对检索

"""
