# 元组 tuple 字符串都 不可被修改,且字符串只能存储字符串
str1 = "'自由','财富','快乐','健康'"
index = str1.index(',')
print(index)

#字符串的替换replace
new_str = str1.replace(",","：")
print(new_str)

# 字符串的分割 split
my_str_list = str1.split(":")
print(my_str_list,type(my_str_list))

#strip 去掉前后空格（不传参数）或去掉前后固定字符（传入参数）
str3 = "'自由','财富','快乐','健康'"
new_str1 = str3.strip()
print(new_str1)
new_str2 = str3.strip("'")
print(new_str2)

#统计出现字符的次数
str4 = "'自由','财富','快乐','健康'"
count = str4.count("'")
print(count)
num = len(str4)
print(num)



# 序列的切片 即从列表元组字符串中截取部分元素组成新的序列

#对list进行切片，从1开始，4结束，步长1 (若参数设置为[：：：]表示从头到尾步长默认为1
my_list = [1,2,3,4,5,6,7,8,9,0]
result1 = my_list[1:4:2]
print(result1)

#步长为负,注意 步长为负，起始下标从后往前算
my_list = [1,2,3,4,5,6,7,8,9,0]
result2 = my_list [9:1:-1]
print(result2)

my_list  = "万过薪月，员序程马黑来，nohtyP学"
result = my_list[9:4:-1]
print(result)

