import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import random
import copy
import xlrd
import xlwt  #对xls文件进行改写
from xlutils.copy import copy as copyy

file = []
data = xlrd.open_workbook("Users.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    file.append(line)  # 将line加入到file中，file是二维list
#file = np.array(file)  # 从二维list变成数组


print(file)
file2 = []
data = xlrd.open_workbook("Severs.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    modified_line = []
    for j, val in enumerate(line):
        if j in [1, 2] and isinstance(val, float):  # 第二列和第三列，并且是浮点数
            modified_line.append(round(val, 2))  # 四舍五入到两位小数
        else:
            modified_line.append(val)
    file2.append(modified_line)  # 将line加入到file中，file是二维list
#file2 = np.array(file2)  # 从二维list变成数组
print(file2)

graph = []
data = xlrd.open_workbook("Edge.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    graph.append(line)  # 将line加入到sever中，sever是二维list
print(graph)