# f =open('test.txt','r',encoding='UTF-8')
# #print(type(f))
# # print(f"读取10个字节的结果：{f.read(10)}")
# # print(f"读取全部内容:{f.read()}")
# # print("~~~~~~~~~~~~~~~~~~~~~~`")
#
# # lines = f.readlines() #读取文件的全部行，封装到列表中
# # print(f"lines对象的类型：{type(lines)}")
# # print(f"lines对象的内容是：{lines}")
#
# # line1 = f.readline() #读取一行输入
# # line2 = f.readline() #读取一行输入
# # line3 = f.readline() #读取一行输入
# # print(f"line1对象的内容是：{line1}")
# # print(f"line2对象的内容是：{line2}")
# # print(f"line3对象的内容是：{line3}")
#
# # for 循环读取数据
# for line in f:
#     print(f"每一行的数据是：{line}")
#
# # close 关闭文件
# f.close()
#
# with  open xxx  as 自动关闭文件
# with open('test.txt','r',encoding='UTF-8') as f:
#     for line in f:
#         print(f"每一行的数据是：{line}")

# 打开文件，以读取模式打开
# f = open("test.txt", "r+", encoding="UTF-8")
# # 方式1：读取全部内容，通过字符串count 方法统iitheima单词数量
# content = f.read()
# count = content.count("我要发财")
# print(f"我要发财在文件中出现了：{count}次")
# # 方式2：读取内容，一行一行读取
# count = 0
# 使用count变量来累iitheima出现的次数
# for line in f:
#     line = line.strip()
#
# # 去除开兴和结尾的空格以及换行符
#     words = line.split(" ")
#
#     for word  in words:
#         if word == "我要发财":
#             count += 1  # 如果单词是itheima，进行数量的累加加工
#判断单词出现次数并累计
# print(f"我统计有{count}次")
#关闭文件


#  r+ 是读写 需要文件存在 正常打开
#  w+ 是读写 文件存在需清空文件，文件不存在创建文件
#  a+ 是读写 文件存在追加到末尾，文件不存在创建文件
#
# f.write("\n我要发财")
# f.flush()
# f.seek(0)
# print(f"读取全部内容:{f.read()}")
# f.close()
#
#

# 打开文件得到文件对象，准备读取
fr = open("bill.txt", "r", encoding="UTF-8")
# 打开文件得到文件对象，准备写入
fw = open("bill.txt.bak", "w", encoding="UTF-8")
# for循坏读取文件
for line in fr:
 line = line.strip()
#判断内容，将满足的内容写出
 if line.split(",")[4] == "测试":
     continue
# continue进入下一次循坏，这一次后面的内容就跳过了
# 将内容写出去
 fw.write(line)
# 由于前面矿内容进行了strip（）的操作，所以要手动的写出换行符
 fw.write("\n")
# cLose2
fr.close()
fw.close()