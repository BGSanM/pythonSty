import shutil
from pathlib import Path
# 基础类型
from os import write

score = 25
score2 = 26
score3 = 27
name = "黑"


# 容器

list = ["3",2,2.22]
tuple = ("2",2,2,33)
dict = {"name" : "名称", "age" : 1}

# print(list)
# print(tuple)
# print(dict.get("age"))

# 控制语句
# if len(list) == 4:
#     print(list)
#     print(score + score2 + score3)
# elif score == 25:
#     print(name)

# for obj in list:
#     if obj != 2.22:
#         print(obj)
#     else:
#         print("yyyy")

# 函数调用
# def add(a,b,c):
#     print()
#     print( "分数是：", a + b + c)
#
# add(score,score2,score3)

# 文件操作

# 读取文件
# 手动挂你
f = open('C:\\Users\\11399\\Desktop\\新建 文本文档.txt','r',encoding='utf-8')
f.close()

# 自动关闭
# with open('C:\\Users\\11399\\Desktop\\新建 文本文档.txt','r',encoding='utf-8') as f:
#     content = f.read()
#     print(content)

# 写入文件
# with open('C:\\Users\\11399\\Desktop\\新建 文本文档.txt','a',encoding='utf-8') as f:
#     f.write('测试文件追加')

# 指针  字节
# with open('C:\\Users\\11399\\Desktop\\新建 文本文档.txt','rb') as f:
#     f.seek(10)  # 跳到第10个字节
#     data = f.read(5)  # 读取5个字节
#     pos = f.tell()  # 当前位置
#     print(data)
#     print(pos)

# 读取二进制
# with open('C:\\Users\\11399\\Desktop\\功能图2025-06-29_12-18-53.png','rb') as f:
#     data = f.read()
    # print(data)

# 复制
# shutil.copy('C:\\Users\\11399\\Desktop\\功能图2025-06-29_12-18-53.png','C:\\Users\\11399\\Desktop\\测试功能.png')


# 文件创建
# desktop = Path.home() / 'Desktop'
# desktop = Path('C:\\Users\\11399\\Desktop\\')
# file_path = desktop / '1.txt'
# file_path.write_text('111', encoding='utf-8')

# demo
desktop = Path.home() / 'Desktop'
file_path = desktop / 'day2Demo.txt'
with open(file_path,'w',encoding='utf-8') as f:
    f.write("在指定位置创建文件并写下内容测试")