import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import math
import random
import copy

import xlwt

sever = []  # 先声明一个空list
sevf = []
state = []
data = xlrd.open_workbook("Severs.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    sever.append(line)  # 将line加入到resArray中，resArray是二维list
sever = np.array(sever)  # 将resArray从二维list变成数组
table = data.sheet_by_index(1)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    sevf.append(line)  # 将line加入到resArray中，resArray是二维list
sevf = np.array(sevf)  # 将resArray从二维list变成数组

table = data.sheet_by_index(2)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    state.append(line)  # 将line加入到state中，state是二维list
state = np.array(state)  # 从二维list变成数组
user = []  # 先声明一个空list
data = xlrd.open_workbook("Users.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    user.append(line)  # 将line加入到user中，ruser是二维list
user = np.array(user)  # 从二维list变成数组
S = len(sever)

file = []
data = xlrd.open_workbook("file.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    file.append(line)  # 将line加入到file中，file是二维list
file = np.array(file)  # 从二维list变成数组
#print(sevf)
#print(user)
#if 10 in sever[3]:
    #print(0)
zf = [0]*len(file)
for i in range(len(file)):
    sj = round(random.choice([-1, 1]) * random.uniform(0.1, 0.2), 2)
    zf[i] = round(file[i][1]*(1+sj))

workbook = xlwt.Workbook()
sheet = workbook.add_sheet('时刻{}'.format(0))
for i in range(len(out)):
    for j in range(len(out[i])):
        sheet.write(i, j, out[i][j])
    sheet.write(i, len(out[i]), flag[i])
workbook.save("Output.xls")

mmm = copy.deepcopy(sever)
mmm[2][2]=100
print(sever)
print(mmm)