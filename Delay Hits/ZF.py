import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import math
import BFS
import random
import copy
import xlwt

file = []
data = xlrd.open_workbook("test/file.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    file.append(line)  # 将line加入到file中，file是二维list
#file = np.array(file)  # 从二维list变成数组

#设置每个文件的获取延迟
zf = [0]*len(file)
for i in range(len(file)):
    sj = round(random.choice([-1, 1]) * random.uniform(0.1, 0.2), 2)
    zf[i] = round(file[i][1]*(1+sj))
print(zf)
workbook = xlwt.Workbook()
sheet = workbook.add_sheet('文件获取延迟')
for i in range(len(zf)):
    sheet.write(i, 0, i+1)
    sheet.write(i, 1, zf[i])
workbook.save("test/ZF.xls")


