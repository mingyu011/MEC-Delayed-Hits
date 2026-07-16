import numpy as np
import pandas as pd
import xlrd  # 读取excel的库
import math
import BFS
import random
import copy
import xlwt
import datetime
starttime = datetime.datetime.now()

#sever[0]是序列  [1]是坐标x    [2]是坐标y     [4]是服务器大小
#sevf是该序列 服务器搭载的文件
#state表示该序列文件的状态，为0就是已搭载，不为0就是剩余延迟
#file[0]是文件序列  [1]是文件大小   [2]是该文件获取延迟
sever = []  # 先声明一个空list
sevf = []
state = []
data = xlrd.open_workbook("test/Severs.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    modified_line = []
    for j, val in enumerate(line):
        if j in [1, 2] and isinstance(val, float):  # 第二列和第三列，并且是浮点数
            modified_line.append(round(val, 3))  # 四舍五入到两位小数
        else:
            modified_line.append(val)
    sever.append(modified_line)  # 将line加入到sever中，sever是二维list
#sever = np.array(sever)  # 从二维list变成数组

table = data.sheet_by_index(1)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    sevf.append(line)  # 将line加入到sevf中，sevf是二维list
#sevf = np.array(sevf)  # 从二维list变成数组

table = data.sheet_by_index(2)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    state.append(line)  # 将line加入到state中，state是二维list
#state = np.array(state)  # 从二维list变成数组
zjstate = [[0]*len(state[0]) for i in range(len(state))]

#获取文件信息，0表示序列  1表示大小
file = []
data = xlrd.open_workbook("test/file.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    file.append(line)  # 将line加入到file中，file是二维list
#file = np.array(file)  # 从二维list变成数组

"""
#设置每个文件的获取延迟
zf = [2,3,2,3,2,3,2,3,2,3]
"""
#获取每个文件获取延迟，根据ZF.py计算
maxz = 0
data = xlrd.open_workbook("test/ZF.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
zff = table.col_values(1)  # 读取每第一列数据
zf = list(map(int,zff))
#print(zf)

T = 0  #设初始时隙m
R = 2  #设置服务器覆盖半径
e = 20  #设置中继单位跳数延迟
cloud = 150  #设置到云的绕过延迟
Alldelay = 150*18 #计算总延迟
Hit = 0  #计算命中率
DelayHit = 0  #计算延迟命中率
Avedelay = 0   #计算平均延迟
slot = 20  #时隙间隔
S = 300   #服务器容量大小
sheets = {}    #创建的工作表数量

#数组中查找指定元素下标函数
def findx(A,a):
    for i in range(len(A)):
        if a == A[i]:
            return i

#计算服务器当前所缓存文件总大小
def sizef(s):
    su = 0
    for i in range(len(s)):
        su = su + file[int(s[i]-1)][1]
    return su


user = []  # 先声明一个空list
data = xlrd.open_workbook("test/Users.xls")  # 读取文件
table = data.sheet_by_index(0)  # 按索引获取工作表，0就是工作表1
for i in range(table.nrows):  # table.nrows表示总行数
    line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
    modified_line = []
    for j, val in enumerate(line):
        if j in [1, 2] and isinstance(val, float):  # 第二列和第三列，并且是浮点数
            modified_line.append(round(val, 2))  # 四舍五入到两位小数
        else:
            modified_line.append(val)
    user.append(modified_line)  # 将line加入到user中，user是二维list
#user = np.array(user)  # 从二维list变成数组

while T < 2:
    usere = []  # 先声明一个空list
    data = xlrd.open_workbook("test/Users.xls")  # 读取文件
    table = data.sheet_by_index(T+1)  # 按索引获取工作表，0就是工作表1
    for i in range(table.nrows):  # table.nrows表示总行数
        line = table.row_values(i)  # 读取每行数据，保存在line里面，line是list
        modified_line = []
        for j, val in enumerate(line):
            if j in [1, 2] and isinstance(val, float):  # 第二列和第三列，并且是浮点数
                modified_line.append(round(val, 2))  # 四舍五入到两位小数
            else:
                modified_line.append(val)
        usere.append(modified_line)  # 将line加入到user中，user是二维list
    #usere = np.array(usere)  # 从二维list变成数组
    for i in range(len(user)):
        user[i].append(usere[i][3])
    T = T + 1


flagm = [[0]*3 for i in range(len(user))]
out = [[-10]*6 for i in range(len(user))]   #0为本地服务器   1为目标服务器     2为处理时间    3为延迟
uu1 = [[0] for i in range(len(user))]
uu2 = [[0] for i in range(len(user))]
uu3 = [[0] for i in range(len(user))]
#out = np.array(out)

#遍历所有用户，计算在其范围内的服务器
around = []
for m in range(len(user)):
    a = []
    for j in range(len(sever)):
        d = math.sqrt(math.pow((user[m][1] - sever[j][1]), 2) + math.pow((user[m][2] - sever[j][2]), 2))
        if d <= R:
            a.append(j+1)
    around.append(a)
#around = np.array(around)  # 从二维list变成数组


#判断每个用户分类
def userflag1(m):

    uu1[m] = [0]
    for j in range(len(around[m])):
        if user[m][3] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][3])] == 0:
            uu1[m][0] = 1
            break
    if uu1[m][0] != 1:
        for j in range(len(sever)):  # 判断所有服务器是否有满足中继要求
            if j+1 not in around[m] and user[m][3] in sevf[j] and state[j][findx(sevf[j], user[m][3])] == 0:
                uu1[m][0] = 2
                break
        for j in range(len(around[m])):  # 判断所有服务器是否有满足本地延迟命中要求
            if user[m][3] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][3])] != 0:
                uu1[m][0] = 2
                break
        for j in range(len(sever)):  # 判断所有服务器是否有满足外地延迟命中要求
            if user[m][3] in sevf[j] and j + 1 not in around[m] and state[j][findx(sevf[j], user[m][3])] != 0:
                uu1[m][0] = 2
                break
    if uu1[m][0] == 0:
        uu1[m][0] = 3
    if uu1[m][0] != 1:
        for l in range(len(around[m])):
            linshi = copy.deepcopy(sevf[around[m][l]-1])
            linshi.append(user[m][3])
            ll = len(linshi) - 1
            if sizef(linshi) <= S:
                uu1[m].append(10*int(around[m][l]))
            if sizef(linshi) > S:
                for k in range(ll):
                    linshi2 = copy.deepcopy(linshi)
                    if state[around[m][l]-1][k] == 0 and zjstate[around[m][l]-1][k] == 0:
                        linshi2.pop(k)
                        if sizef(linshi2) <= S:
                            uu1[m].append(10 * around[m][l]+k+1)
                if ll == 3:
                    if 10*around[m][l]+1 not in uu1[m] and 10*around[m][l]+2 not in uu1[m] and state[around[m][l]-1][0] == 0 and state[around[m][l]-1][1] == 0 and zjstate[around[m][l]-1][0] == 0 and zjstate[around[m][l]-1][1] == 0:
                        uu1[m].append(100 * around[m][l] + 12)
                    if 10*around[m][l]+1 not in uu1[m] and 10*around[m][l]+3 not in uu1[m] and state[around[m][l]-1][0] == 0 and state[around[m][l]-1][2] == 0 and zjstate[around[m][l]-1][0] == 0 and zjstate[around[m][l]-1][2] == 0:
                        uu1[m].append(100 * around[m][l] + 13)
                    if 10*around[m][l]+2 not in uu1[m] and 10*around[m][l]+3 not in uu1[m] and state[around[m][l]-1][1] == 0 and state[around[m][l]-1][2] == 0 and zjstate[around[m][l]-1][1] == 0 and zjstate[around[m][l]-1][2] == 0:
                        uu1[m].append(100 * around[m][l] + 23)

def userflag2(m):

    uu2[m] = [0]
    for j in range(len(around[m])):
        if user[m][4] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][4])] == 0:
            uu2[m][0] = 1
            break
    if uu2[m][0] != 2:
        for j in range(len(sever)):  # 判断所有服务器是否有满足中继要求
            if j + 1 not in around[m] and user[m][4] in sevf[j] and state[j][findx(sevf[j], user[m][4])] == 0:
                uu2[m][0] = 2
                break
        for j in range(len(around[m])):  # 判断所有服务器是否有满足本地延迟命中要求
            if user[m][4] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][4])] != 0:
                uu2[m][0] = 2
                break
        for j in range(len(sever)):  # 判断所有服务器是否有满足外地延迟命中要求
            if user[m][4] in sevf[j] and j + 1 not in around[m] and state[j][findx(sevf[j], user[m][4])] != 0:
                uu2[m][0] = 2
                break
    if uu2[m][0] == 0:
        uu2[m][0] = 3
    if uu2[m][0] != 1:
        for l in range(len(around[m])):
            linshi = copy.deepcopy(sevf[around[m][l] - 1])
            linshi.append(user[m][4])
            ll = len(linshi) - 1
            if sizef(linshi) <= S:
                uu2[m].append(10 * int(around[m][l]))
            if sizef(linshi) > S:
                for k in range(ll):
                    linshi2 = copy.deepcopy(linshi)
                    if state[around[m][l] - 1][k] == 0 and zjstate[around[m][l] - 1][k] == 0:
                        linshi2.pop(k)
                        if sizef(linshi2) <= S:
                            uu2[m].append(10 * around[m][l] + k + 1)
                if ll == 3:
                    if 10 * around[m][l] + 1 not in uu2[m] and 10 * around[m][l] + 2 not in uu2[m] and state[around[m][l]-1][0] == 0 and state[around[m][l]-1][1] == 0 and zjstate[around[m][l]-1][0] == 0 and zjstate[around[m][l]-1][1] == 0:
                        uu2[m].append(100 * around[m][l] + 12)
                    if 10 * around[m][l] + 1 not in uu2[m] and 10 * around[m][l] + 3 not in uu2[m] and state[around[m][l]-1][0] == 0 and state[around[m][l]-1][2] == 0 and zjstate[around[m][l]-1][0] == 0 and zjstate[around[m][l]-1][2] == 0:
                        uu2[m].append(100 * around[m][l] + 13)
                    if 10 * around[m][l] + 2 not in uu2[m] and 10 * around[m][l] + 3 not in uu2[m] and state[around[m][l]-1][1] == 0 and state[around[m][l]-1][2] == 0 and zjstate[around[m][l]-1][1] == 0 and zjstate[around[m][l]-1][2] == 0:
                        uu2[m].append(100 * around[m][l] + 23)

def userflag3(m):

    uu3[m] = [0]
    for j in range(len(around[m])):
        if user[m][5] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][5])] == 0:
            uu3[m][0] = 1
            break
    if uu3[m][0] != 2:
        for j in range(len(sever)):  # 判断所有服务器是否有满足中继要求
            if j + 1 not in around[m] and user[m][5] in sevf[j] and state[j][findx(sevf[j], user[m][5])] == 0:
                uu3[m][0] = 2
                break
        for j in range(len(around[m])):  # 判断所有服务器是否有满足本地延迟命中要求
            if user[m][5] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][5])] != 0:
                uu3[m][0] = 2
                break
        for j in range(len(sever)):  # 判断所有服务器是否有满足外地延迟命中要求
            if user[m][5] in sevf[j] and j + 1 not in around[m] and state[j][findx(sevf[j], user[m][5])] != 0:
                uu3[m][0] = 2
                break
    if uu3[m][0] == 0:
        uu3[m][0] = 3
    if uu3[m][0] != 1:
        for l in range(len(around[m])):
            linshi = copy.deepcopy(sevf[around[m][l] - 1])
            linshi.append(user[m][5])
            ll = len(linshi) - 1
            if sizef(linshi) <= S:
                uu3[m].append(10 * int(around[m][l]))
            if sizef(linshi) > S:
                for k in range(ll):
                    linshi2 = copy.deepcopy(linshi)
                    if state[around[m][l] - 1][k] == 0 and zjstate[around[m][l] - 1][k] == 0:
                        linshi2.pop(k)
                        if sizef(linshi2) <= S:
                            uu3[m].append(10 * around[m][l] + k + 1)
                if ll == 3:
                    if 10 * around[m][l] + 1 not in uu3[m] and 10 * around[m][l] + 2 not in uu3[m] and state[around[m][l]-1][0] == 0 and state[around[m][l]-1][1] == 0 and zjstate[around[m][l]-1][0] == 0 and zjstate[around[m][l]-1][1] == 0:
                        uu3[m].append(100 * around[m][l] + 12)
                    if 10 * around[m][l] + 1 not in uu3[m] and 10 * around[m][l] + 3 not in uu3[m] and state[around[m][l]-1][0] == 0 and state[around[m][l]-1][2] == 0 and zjstate[around[m][l]-1][0] == 0 and zjstate[around[m][l]-1][2] == 0:
                        uu3[m].append(100 * around[m][l] + 13)
                    if 10 * around[m][l] + 2 not in uu3[m] and 10 * around[m][l] + 3 not in uu3[m] and state[around[m][l]-1][1] == 0 and state[around[m][l]-1][2] == 0 and zjstate[around[m][l]-1][1] == 0 and zjstate[around[m][l]-1][2] == 0:
                        uu3[m].append(100 * around[m][l] + 23)

def BD(m,k,Tf):
    out[m][5] = user[m][k]
    for j in range(len(around[m])):
        if user[m][k] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][k])] == 0:  # 判断本地服务器是否有存储所请求文件
            out[m][0] = around[m][j]
            out[m][1] = around[m][j]
            out[m][2] = Tf
            out[m][3] = 0
            out[m][4] = -1
            flagm[m][k-3] = 1  # 将所有能在本地处理的用户请求flag置为1
            break

def BZ(m, kk, Tf):
    out[m][5] = user[m][kk]
    # 中继处理结果
    # 判断服务器群中是否有满足条件的中继情况
    fins = []
    b = cloud
    if flagm[m][kk - 3] == 0:
        for j in range(len(sever)):
            if user[m][kk] in sevf[j] and state[j][findx(sevf[j], user[m][kk])] == 0:  # 判断所有服务器是否有存储所请求文件
                fins.append(j)

    if len(fins) != 0:
        # 调用BFS文件中函数计算最短路径
        for i in range(len(fins)):
            for k in range(len(around[m])):
                de = e * BFS.BFS(fins[i], around[m][k] - 1)
                if de <= b:
                    b = de
                    out[m][0] = around[m][k]
                    out[m][1] = fins[i] + 1
                    out[m][2] = Tf + math.ceil(de) // slot + 1
                    out[m][3] = de
                    out[m][4] = -2
                    flagm[m][kk - 3] = 2
                else:
                    continue
        if flagm[m][kk - 3] == 2:
            zjstate[out[m][1]-1][findx(sevf[out[m][1]-1], user[m][kk])] = out[m][3]

    # 中继与延迟命中混合比较处理结果
    ffes = []
    flag2 = 0
    if flagm[m][kk - 3] == 2:
        b2 = out[m][3]
        for j in range(len(around[m])):
            # 判断本地服务器是否有正在存储（fetching）所请求文件,按照算法思想，本地服务器相邻不可能存在多个同时获取，成本太高
            if user[m][kk] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])] != 0:
                flag2 = 1
                for l in range(len(sever)):
                    if l != around[m][j] - 1:
                        if user[m][kk] in sevf[l] and state[l][findx(sevf[l], user[m][kk])] != 0:  # 如果有，则先判断非本地服务器是否有正在存储（fetching）所请求文件
                            ffes.append(l)

                if len(ffes) != 0:  # 本地服务器是有正在存储（fetching）所请求文件,而外面也有，需要进一步比较
                    for i in range(len(ffes)):
                        for k in range(len(around[m])):
                            de2 = max(e * BFS.BFS(ffes[i], around[m][k] - 1),
                                      state[ffes[i]][findx(sevf[ffes[i]], user[m][kk])])
                            if de2 <= b2:
                                b2 = de2
                                out[m][0] = around[m][k]
                                out[m][1] = ffes[i] + 1  # 求出本地到外地，延迟命中与中继最大值   这整个集合里的最小值b2
                                flagm[m][kk - 3] = 52
                            else:
                                continue

                    if flagm[m][kk - 3] == 52:
                        if state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])] <= b2:
                            out[m][0] = around[m][j]
                            out[m][1] = around[m][j]
                            out[m][2] = Tf + math.ceil(
                                state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])]) // slot + 1
                            out[m][3] = state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])]
                            out[m][4] = -3
                        else:
                            out[m][2] = T + math.ceil(b2) // slot + 1
                            out[m][3] = b2
                            out[m][4] = -4
                            zjstate[out[m][1] - 1][findx(sevf[out[m][1] - 1], user[m][kk])] = out[m][3]

                if len(ffes) == 0:  # 本地服务器是有正在存储（fetching）所请求文件,而外面没有
                    if state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])] <= out[m][3]:
                        out[m][0] = around[m][j]
                        out[m][1] = around[m][j]
                        out[m][2] = Tf + math.ceil(state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])]) // slot + 1
                        out[m][3] = state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])]
                        flagm[m][kk - 3] = 51  # 将所有能在本地处理的用户请求flag置为1
                        out[m][4] = -3

        if flag2 == 0:  # 本地服务器没有正在存储（fetching）所请求文件
            for l in range(len(sever)):
                if user[m][kk] in sevf[l] and state[l][findx(sevf[l], user[m][kk])] != 0:  # 判断非本地服务器是否有正在存储（fetching）所请求文件
                    ffes.append(l)

            if len(ffes) != 0:  # 本地服务器没有正在存储（fetching）所请求文件,而外面有
                for i in range(len(ffes)):
                    for k in range(len(around[m])):
                        de2 = max(e * BFS.BFS(ffes[i], around[m][k] - 1),
                                  state[ffes[i]][findx(sevf[ffes[i]], user[m][kk])])
                        if de2 <= b2:
                            b2 = de2
                            out[m][0] = around[m][k]
                            out[m][1] = ffes[i] + 1
                            out[m][2] = Tf + math.ceil(b2) // slot + 1
                            out[m][3] = b2
                            flagm[m][kk - 3] = 53
                            out[m][4] = -4
                        else:
                            continue
                if flagm[m][kk - 3] == 53:
                    zjstate[out[m][1] - 1][findx(sevf[out[m][1] - 1], user[m][kk])] = out[m][3]

    # 非本地与中继  的延迟命中处理结果
    # 判断服务器群中是否存在延迟命中情况
    ffes = []
    b2 = cloud
    flag2 = 0
    if flagm[m][kk - 3] == 0:
        for j in range(len(around[m])):
            # 判断本地服务器是否有正在存储（fetching）所请求文件,按照算法思想，本地服务器相邻不可能存在多个同时获取，成本太高
            if user[m][kk] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])] != 0:
                flag2 = 1
                for l in range(len(sever)):
                    if l != around[m][j] - 1:
                        if user[m][kk] in sevf[l] and state[l][findx(sevf[l], user[m][kk])] != 0:  # 如果有，则先判断非本地服务器是否有正在存储（fetching）所请求文件
                            ffes.append(l)

                if len(ffes) != 0:  # 本地服务器是有正在存储（fetching）所请求文件,而外面也有，需要进一步比较
                    for i in range(len(ffes)):
                        for k in range(len(around[m])):
                            de2 = max(e * BFS.BFS(ffes[i], around[m][k] - 1),
                                      state[ffes[i]][findx(sevf[ffes[i]], user[m][kk])])
                            if de2 <= b2:
                                b2 = de2
                                out[m][0] = around[m][k]
                                out[m][1] = ffes[i] + 1  # 求出本地到外地，延迟命中与中继最大值   这整个集合里的最小值b2
                                flagm[m][kk - 3] = 52
                            else:
                                continue

                    if flagm[m][kk - 3] == 52:
                        if state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])] <= b2:
                            out[m][0] = around[m][j]
                            out[m][1] = around[m][j]
                            out[m][2] = Tf + math.ceil(
                                state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])]) // slot + 1
                            out[m][3] = state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])]
                            out[m][4] = -3
                        else:
                            out[m][2] = T + math.ceil(b2) // slot + 1
                            out[m][3] = b2
                            out[m][4] = -4
                            zjstate[out[m][1] - 1][findx(sevf[out[m][1] - 1], user[m][kk])] = out[m][3]

                if len(ffes) == 0 or flagm[m][kk - 3] == 0:  # 本地服务器是有正在存储（fetching）所请求文件,而外面没有

                    out[m][0] = around[m][j]
                    out[m][1] = around[m][j]
                    out[m][2] = Tf + math.ceil(
                        state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])]) // slot + 1
                    out[m][3] = state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][kk])]
                    flagm[m][kk - 3] = 51  # 将所有能在本地处理的用户请求flag置为1
                    out[m][4] = -3

        if flag2 == 0:  # 本地服务器没有正在存储（fetching）所请求文件
            for l in range(len(sever)):
                if user[m][kk] in sevf[l] and state[l][findx(sevf[l], user[m][kk])] != 0:  # 判断非本地服务器是否有正在存储（fetching）所请求文件
                    ffes.append(l)

            if len(ffes) != 0:  # 本地服务器没有正在存储（fetching）所请求文件,而外面有
                for i in range(len(ffes)):
                    for k in range(len(around[m])):
                        de2 = max(e * BFS.BFS(ffes[i], around[m][k] - 1),
                                  state[ffes[i]][findx(sevf[ffes[i]], user[m][kk])])
                        if de2 <= b2:
                            b2 = de2
                            out[m][0] = around[m][k]
                            out[m][1] = ffes[i] + 1
                            out[m][2] = Tf + math.ceil(b2) // slot + 1
                            out[m][3] = b2
                            flagm[m][kk - 3] = 53
                            out[m][4] = -4
                        else:
                            continue
                if flagm[m][kk - 3] == 53:
                    zjstate[out[m][1] - 1][findx(sevf[out[m][1] - 1], user[m][kk])] = out[m][3]




def RG(m,k,Tf):
    out[m][5] = user[m][k]
    he = len(around[m])
    minw = random.randint(1, he)  # 随机选择范围内服务器
    minflags = around[m][minw - 1]
    out[m][0] = minflags
    out[m][1] = minflags
    out[m][2] = Tf + math.ceil(cloud) // slot + 1
    out[m][3] = cloud
    out[m][4] = -5
    flagm[m][k-3] = 4

def FE(m,k,Tf,uu):
    out[m][5] = user[m][k]
    if uu >=10 and uu <=100:
        s = uu//10
        fl = uu%10
    if uu > 100:
        s = uu//100
        fl = uu%100
    out[m][0] = s
    out[m][1] = s
    out[m][2] = Tf + math.ceil(zf[int(user[m][k]-1)])//slot + 1
    out[m][3] = zf[int(user[m][k]-1)]
    flagm[m][k-3] = 3
    out[m][4] = uu
    if fl == 0:
        sevf[s-1].append(user[m][k])
        state[s-1].append(zf[int(user[m][k]-1)])
        zjstate[s-1].append(0)
    if fl == 1:
        sevf[s-1].pop(0)
        state[s-1].pop(0)
        zjstate[s-1].pop(0)
        sevf[s-1].append(user[m][k])
        state[s-1].append(zf[int(user[m][k] - 1)])
        zjstate[s-1].append(0)
    if fl == 2:
        sevf[s-1].pop(1)
        state[s-1].pop(1)
        zjstate[s-1].pop(1)
        sevf[s-1].append(user[m][k])
        state[s-1].append(zf[int(user[m][k] - 1)])
        zjstate[s-1].append(0)
    if fl == 3:
        sevf[s-1].pop(2)
        state[s-1].pop(2)
        zjstate[s-1].pop(2)
        sevf[s-1].append(user[m][k])
        state[s-1].append(zf[int(user[m][k] - 1)])
        zjstate[s-1].append(0)
    if fl == 12:
        sevf[s-1].pop(0)
        state[s-1].pop(0)
        zjstate[s-1].pop(0)
        sevf[s-1].pop(0)
        state[s-1].pop(0)
        zjstate[s-1].pop(0)
        sevf[s-1].append(user[m][k])
        state[s-1].append(zf[int(user[m][k] - 1)])
        zjstate[s-1].append(0)
    if fl == 13:
        sevf[s-1].pop(0)
        state[s-1].pop(0)
        zjstate[s-1].pop(0)
        sevf[s-1].pop(1)
        state[s-1].pop(1)
        zjstate[s-1].pop(1)
        sevf[s-1].append(user[m][k])
        state[s-1].append(zf[int(user[m][k] - 1)])
        zjstate[s-1].append(0)
    if fl == 23:
        sevf[s-1].pop(1)
        state[s-1].pop(1)
        zjstate[s-1].pop(1)
        sevf[s-1].pop(1)
        state[s-1].pop(1)
        zjstate[s-1].pop(1)
        sevf[s-1].append(user[m][k])
        state[s-1].append(zf[int(user[m][k] - 1)])
        zjstate[s-1].append(0)


def cot(m,k,Tf,aa):
    global delay
    if aa == 1:
        flagm[m][k-3] = 0
        BD(m,k,Tf)
        delay = delay + out[m][3]
    if aa == 2:
        flagm[m][k - 3] = 0
        BZ(m,k,Tf)
        delay = delay + out[m][3]
    if aa == 3:
        flagm[m][k - 3] = 0
        RG(m,k,Tf)
        delay = delay + out[m][3]
    if aa >= 10:
        flagm[m][k - 3] = 0
        FE(m,k,Tf,aa)
        delay = delay + out[m][3]


def st():
    for i in range(len(state)):
        for j in range(len(state[i])):
            if state[i][j] != 0:
                if state[i][j] < slot:
                    state[i][j] = 0
                else:
                    state[i][j] = state[i][j] - slot
    for i in range(len(zjstate)):
        for j in range(len(zjstate[i])):
            if zjstate[i][j] != 0:
                if zjstate[i][j] < slot:
                    zjstate[i][j] = 0
                else:
                    zjstate[i][j] = zjstate[i][j] - slot

yuansevf = copy.deepcopy(sevf)
yuanstate = copy.deepcopy(state)
yuanzjstate = copy.deepcopy(zjstate)
yuanout = copy.deepcopy(out)
delay = 0


#print(around)
userflag1(0)
print(around)
for a1 in range(len(uu1[0])):#01
    out = copy.deepcopy(yuanout)
    sevf = copy.deepcopy(yuansevf)
    state = copy.deepcopy(yuanstate)
    zjstate = copy.deepcopy(yuanzjstate)
    delay = 0
    cot(0,3,0,uu1[0][a1])
    sevf1 = copy.deepcopy(sevf)
    state1 = copy.deepcopy(state)
    zjstate1 = copy.deepcopy(zjstate)
    out1 = copy.deepcopy(out)
    d1 = delay
    userflag1(1)
    for a2 in range(len(uu1[1])):#02
        sevf = copy.deepcopy(sevf1)
        state = copy.deepcopy(state1)
        zjstate = copy.deepcopy(zjstate1)
        out = copy.deepcopy(out1)
        delay = d1
        cot(1, 3, 0, uu1[1][a2])
        sevf2 = copy.deepcopy(sevf)
        state2 = copy.deepcopy(state)
        zjstate2 = copy.deepcopy(zjstate)
        out2 = copy.deepcopy(out)
        d2 = delay
        userflag1(2)
        for a3 in range(len(uu1[2])):#03
            sevf = copy.deepcopy(sevf2)
            state = copy.deepcopy(state2)
            zjstate = copy.deepcopy(zjstate2)
            out = copy.deepcopy(out2)
            delay = d2
            cot(2, 3, 0, uu1[2][a3])
            sevf3 = copy.deepcopy(sevf)
            state3 = copy.deepcopy(state)
            zjstate3 = copy.deepcopy(zjstate)
            out3 = copy.deepcopy(out)
            d3 = delay
            userflag1(3)
            for a4 in range(len(uu1[3])):#04
                sevf = copy.deepcopy(sevf3)
                state = copy.deepcopy(state3)
                zjstate = copy.deepcopy(zjstate3)
                out = copy.deepcopy(out3)
                delay = d3
                cot(3, 3, 0, uu1[3][a4])
                sevf4 = copy.deepcopy(sevf)
                state4 = copy.deepcopy(state)
                zjstate4 = copy.deepcopy(zjstate)
                out4 = copy.deepcopy(out)
                d4 = delay
                userflag1(4)
                for a5 in range(len(uu1[4])):#05
                    sevf = copy.deepcopy(sevf4)
                    state = copy.deepcopy(state4)
                    zjstate = copy.deepcopy(zjstate4)
                    out = copy.deepcopy(out4)
                    delay = d4
                    cot(4, 3, 0, uu1[4][a5])
                    sevf5 = copy.deepcopy(sevf)
                    state5 = copy.deepcopy(state)
                    zjstate5 = copy.deepcopy(zjstate)
                    out5 = copy.deepcopy(out)
                    d5 = delay
                    userflag1(5)
                    for a6 in range(len(uu1[5])):#06
                        sevf = copy.deepcopy(sevf5)
                        state = copy.deepcopy(state5)
                        zjstate = copy.deepcopy(zjstate5)
                        out = copy.deepcopy(out5)
                        delay = d5
                        cot(5, 3, 0, uu1[5][a6])
                        st()
                        sevf6 = copy.deepcopy(sevf)
                        state6 = copy.deepcopy(state)
                        zjstate6 = copy.deepcopy(zjstate)
                        out6 = copy.deepcopy(out)
                        d6 = delay
                        uu2 = [[0] for i in range(len(user))]
                        #print(uu2)
                        userflag2(0)

                        for a7 in range(len(uu2[0])):#07
                            sevf = copy.deepcopy(sevf6)
                            state = copy.deepcopy(state6)
                            zjstate = copy.deepcopy(zjstate6)
                            out = copy.deepcopy(yuanout)
                            delay = d6
                            cot(0, 4, 1, uu2[0][a7])
                            sevf7 = copy.deepcopy(sevf)
                            state7 = copy.deepcopy(state)
                            zjstate7 = copy.deepcopy(zjstate)
                            out7 = copy.deepcopy(out)
                            d7 = delay
                            userflag2(1)
                            for a8 in range(len(uu2[1])):#08
                                sevf = copy.deepcopy(sevf7)
                                state = copy.deepcopy(state7)
                                zjstate = copy.deepcopy(zjstate7)
                                out = copy.deepcopy(out7)
                                delay = d7
                                cot(1, 4, 1, uu2[1][a8])
                                sevf8 = copy.deepcopy(sevf)
                                state8 = copy.deepcopy(state)
                                zjstate8 = copy.deepcopy(zjstate)
                                out8 = copy.deepcopy(out)
                                d8 = delay
                                userflag2(2)
                                for a9 in range(len(uu2[2])):#09
                                    sevf = copy.deepcopy(sevf8)
                                    state = copy.deepcopy(state8)
                                    zjstate = copy.deepcopy(zjstate8)
                                    out = copy.deepcopy(out8)
                                    delay = d8
                                    cot(2, 4, 1, uu2[2][a9])
                                    sevf9 = copy.deepcopy(sevf)
                                    state9 = copy.deepcopy(state)
                                    zjstate9 = copy.deepcopy(zjstate)
                                    out9 = copy.deepcopy(out)
                                    d9 = delay
                                    userflag2(3)
                                    for a10 in range(len(uu2[3])):#10
                                        sevf = copy.deepcopy(sevf9)
                                        state = copy.deepcopy(state9)
                                        zjstate = copy.deepcopy(zjstate9)
                                        out = copy.deepcopy(out9)
                                        delay = d9
                                        cot(3, 4, 1, uu2[3][a10])
                                        sevf10 = copy.deepcopy(sevf)
                                        state10 = copy.deepcopy(state)
                                        zjstate10 = copy.deepcopy(zjstate)
                                        out10 = copy.deepcopy(out)
                                        d10 = delay
                                        userflag2(4)
                                        for a11 in range(len(uu2[4])):#11
                                            sevf = copy.deepcopy(sevf10)
                                            state = copy.deepcopy(state10)
                                            zjstate = copy.deepcopy(zjstate10)
                                            out = copy.deepcopy(out10)
                                            delay = d10
                                            cot(4, 4, 1, uu2[4][a11])
                                            sevf11 = copy.deepcopy(sevf)
                                            state11 = copy.deepcopy(state)
                                            zjstate11 = copy.deepcopy(zjstate)
                                            out11 = copy.deepcopy(out)
                                            d11 = delay
                                            userflag2(5)
                                            for a12 in range(len(uu2[5])):#12
                                                sevf = copy.deepcopy(sevf11)
                                                state = copy.deepcopy(state11)
                                                zjstate = copy.deepcopy(zjstate11)
                                                out = copy.deepcopy(out11)
                                                delay = d11
                                                cot(5, 4, 1, uu2[5][a12])
                                                st()
                                                sevf12 = copy.deepcopy(sevf)
                                                state12 = copy.deepcopy(state)
                                                zjstate12 = copy.deepcopy(zjstate)
                                                out12 = copy.deepcopy(out)
                                                d12 = delay
                                                uu3 = [[0] for i in range(len(user))]
                                                #print(uu3)
                                                userflag3(0)

                                                for a13 in range(len(uu3[0])):#13
                                                    sevf = copy.deepcopy(sevf12)
                                                    state = copy.deepcopy(state12)
                                                    zjstate = copy.deepcopy(zjstate12)
                                                    out = copy.deepcopy(yuanout)
                                                    delay = d12
                                                    cot(0, 5, 2, uu3[0][a13])
                                                    sevf13 = copy.deepcopy(sevf)
                                                    state13 = copy.deepcopy(state)
                                                    zjstate13 = copy.deepcopy(zjstate)
                                                    out13 = copy.deepcopy(out)
                                                    d13 = delay
                                                    userflag3(1)
                                                    for a14 in range(len(uu3[1])):#14
                                                        sevf = copy.deepcopy(sevf13)
                                                        state = copy.deepcopy(state13)
                                                        zjstate = copy.deepcopy(zjstate13)
                                                        out = copy.deepcopy(out13)
                                                        delay = d13
                                                        cot(1, 5, 2, uu3[1][a14])
                                                        sevf14 = copy.deepcopy(sevf)
                                                        state14 = copy.deepcopy(state)
                                                        zjstate14 = copy.deepcopy(zjstate)
                                                        out14 = copy.deepcopy(out)
                                                        d14 = delay
                                                        userflag3(2)
                                                        for a15 in range(len(uu3[2])):#15
                                                            sevf = copy.deepcopy(sevf14)
                                                            state = copy.deepcopy(state14)
                                                            zjstate = copy.deepcopy(zjstate14)
                                                            out = copy.deepcopy(out14)
                                                            delay = d14
                                                            cot(2, 5, 2, uu3[2][a15])
                                                            sevf15 = copy.deepcopy(sevf)
                                                            state15 = copy.deepcopy(state)
                                                            zjstate15 = copy.deepcopy(zjstate)
                                                            out15 = copy.deepcopy(out)
                                                            d15 = delay
                                                            userflag3(3)
                                                            for a16 in range(len(uu3[3])):#16
                                                                sevf = copy.deepcopy(sevf15)
                                                                state = copy.deepcopy(state15)
                                                                zjstate = copy.deepcopy(zjstate15)
                                                                out = copy.deepcopy(out15)
                                                                delay = d15
                                                                cot(3, 5, 2, uu3[3][a16])
                                                                sevf16 = copy.deepcopy(sevf)
                                                                state16 = copy.deepcopy(state)
                                                                zjstate16 = copy.deepcopy(zjstate)
                                                                out16 = copy.deepcopy(out)
                                                                d16 = delay
                                                                userflag3(4)
                                                                for a17 in range(len(uu3[4])):#17
                                                                    sevf = copy.deepcopy(sevf16)
                                                                    state = copy.deepcopy(state16)
                                                                    zjstate = copy.deepcopy(zjstate16)
                                                                    out = copy.deepcopy(out16)
                                                                    delay = d16
                                                                    cot(4, 5, 2, uu3[4][a17])
                                                                    sevf17 = copy.deepcopy(sevf)
                                                                    state17 = copy.deepcopy(state)
                                                                    zjstate17 = copy.deepcopy(zjstate)
                                                                    out17 = copy.deepcopy(out)
                                                                    d17 = delay
                                                                    userflag3(5)
                                                                    for a18 in range(len(uu3[5])):#18
                                                                        sevf = copy.deepcopy(sevf17)
                                                                        state = copy.deepcopy(state17)
                                                                        zjstate = copy.deepcopy(zjstate17)
                                                                        out = copy.deepcopy(out17)
                                                                        delay = d17
                                                                        cot(5, 5, 2, uu3[5][a18])
                                                                        out18 = copy.deepcopy(out)
                                                                        if Alldelay > delay:
                                                                            Alldelay = delay
                                                                            outz1 = copy.deepcopy(out6)
                                                                            outz2 = copy.deepcopy(out12)
                                                                            outz3 = copy.deepcopy(out18)
                                                                            print(outz1)
                                                                            print(outz2)
                                                                            print(outz3)
                                                                            print(Alldelay)




print("最优总延时为：",Alldelay)
endtime = datetime.datetime.now()
print("计算时间为：", endtime - starttime)
"""
out函数：
1：本地服务器
2：目标服务器
3：在第几个时隙可以完成处理
4：延迟时间
5：判断标志    -1 本地处理   -2 中继处理   -3 本地延迟处理  -4 外地延迟处理  -5 绕过  大于等于10 最高位表示获取的服务器，后位表示替换策略索引
6：处理的请求文件
"""
workbook = xlwt.Workbook()
sheets[0] = workbook.add_sheet('时刻{}'.format(0))
for i in range(len(outz1)):
    for j in range(len(outz1[i])):
        sheets[0].write(i, j, outz1[i][j])

sheets[1] = workbook.add_sheet('时刻{}'.format(1))
for i in range(len(outz2)):
    for j in range(len(outz2[i])):
        sheets[1].write(i, j, outz2[i][j])

sheets[2] = workbook.add_sheet('时刻{}'.format(2))
for i in range(len(outz3)):
    for j in range(len(outz3[i])):
        sheets[2].write(i, j, outz3[i][j])

workbook.save("Output OPT.xls")


for i in range(len(outz1)):
    if outz1[i][4] == -1 or outz1[i][4] == -2:
        Hit = Hit + 1
    if outz1[i][4] == -3 or outz1[i][4] == -4:
        DelayHit = DelayHit + 1

for i in range(len(outz2)):
    if outz2[i][4] == -1 or outz2[i][4] == -2:
        Hit = Hit + 1
    if outz2[i][4] == -3 or outz2[i][4] == -4:
        DelayHit = DelayHit + 1

for i in range(len(outz3)):
    if outz3[i][4] == -1 or outz3[i][4] == -2:
        Hit = Hit + 1
    if outz3[i][4] == -3 or outz3[i][4] == -4:
        DelayHit = DelayHit + 1

al = 18
Avedelay = round(Alldelay/al, 2)
Hit = "%.2f"%(float(Hit/al)*100)+"%"
DelayHit = "%.2f"%(float(DelayHit/al)*100)+"%"
print("总延迟为：{}".format(Alldelay))
print("平均总延迟为：{}".format(Avedelay))
print("命中率为：{}".format(Hit))
print("延迟命中率为：{}".format(DelayHit))





