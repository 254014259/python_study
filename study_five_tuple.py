# 元组 tuple 字符串都 不可被修改
t1 = ('自由','财富','快乐','健康')
print(f"ti的类型是{type(t1)}")
t2 = ("好运",)# 单个元素的元组后需要加一个逗号，否则认为是字符串
print(f"ti的类型是{type(t2)}")
t3 = ((1,2,3),(4,5,6))
#取出元素通过索引下标
num = t3[1][1]
print(num)

index = t1.index("快乐")
print(index)

lens = len(t1)
print(lens)