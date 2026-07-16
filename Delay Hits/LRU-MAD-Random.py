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
for i in range(len(zf)):
    if maxz <= zf[i]:
        maxz = zf[i]
#print(maxz)
ZF0 = (maxz+1)*maxz/2

#设置初始LRU标志位
lruf = [[0]*len(file) for i in range(len(sever))]
#初始化权值
fsweight = [[0]*len(file) for i in range(len(sever))]
#设置每个文件在每个服务器中的权值初始值，即Aggdelay和cumudelay
fscumdelay = [[0]*len(file) for i in range(len(sever))]
for i in range(len(sever)):
    for j in range(len(file)):
        fscumdelay[i][j] = 0
        if j+1 in sevf[i]:
            fsweight[i][j] = zf[j]
        else:
            fsweight[i][j] = 0
#fscumdelay = np.array(fscumdelay)
#fsweight = np.array(fsweight)
#print(fsweight)

#计算每个服务器中当前时刻正在获取的文件数量
sfetchingnum = [0]*len(sever)
def upfetchnum():
    for i in range(len(sfetchingnum)):
        sfetchingnum[i] = 0
    for i in range(len(sever)):
        for j in range(len(state[i])):
            if state[i][j] != 0:
                sfetchingnum[i] = sfetchingnum[i] + 1

T = 0  #设初始时隙
R = 2  #设置服务器覆盖半径
e = 20  #设置中继单位跳数延迟
cloud = 150  #设置到云的绕过延迟
r = 0.1 #权值计算参数
Alldelay = 0 #计算总延迟
Hit = 0  #计算命中率
DelayHit = 0  #计算延迟命中率
Avedelay = 0   #计算平均延迟
slot = 20  #时隙间隔
sheets = {}    #创建的工作表数量

#数组中查找指定元素下标函数
def findx(A,a):
    for i in range(len(A)):
        if a == A[i]:
            return i

def weight(s, f, l):
    s = int(s)
    f = int(f)
    #print(s)
    #print(f)
    if f+1 not in sevf[s]:
        fscumdelay[s][f] = fscumdelay[s][f] + zf[f]
        sfetchingnum[s] = sfetchingnum[s] + 1
    if f+1 in sevf[s]:# and state[s][findx(sevf[s],f+1)] != 0:
        fscumdelay[s][f] = fscumdelay[s][f] +l
    """if f+1 in sevf[s] and state[s][findx(sevf[s],f+1)] == 0:
        fscumdelay[s][f] = fscumdelay[s][f] + zf[f]"""

    # if sfetchingnum[s] != 0:
    #     aggdelay = round(fscumdelay[s][f]/sfetchingnum[s],2)
    # if sfetchingnum[s] == 0:
    #     aggdelay = fscumdelay[s][f]
    #aggdelay = fscumdelay[s][f]
    #print(l)
    #print(fscumdelay[s][f])
    #print(sfetchingnum[s])
    #print(aggdelay)
    fsweight[s][f] = fscumdelay[s][f]
    #print(fsweight[s][f])

#计算服务器当前所缓存文件总大小
def sizef(s):
    su = 0
    for i in range(len(s)):
        su = su + file[int(s[i]-1)][1]
    return su


workbook = xlwt.Workbook()
#时隙循环开始
while T < slot*60:

    upfetchnum()
    Tf = T//slot
    user = []  # 先声明一个空list
    data = xlrd.open_workbook("test/Users.xls")  # 读取文件
    table = data.sheet_by_index(Tf)  # 按索引获取工作表，0就是工作表1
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

    flag = [0]*len(user)
    out = [[-1]*4 for i in range(len(user))]   #0为本地服务器   1为目标服务器     2为处理时间    3为延迟
    out2 = [[-1] * 4 for i in range(len(user))]  # 0为本地服务器   1为目标服务器     2为处理时间    3为延迟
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


#本地处理结果
    # 计算两点之间距离，判断用户是否在服务器范围内
    for m in range(len(user)):
        for j in range(len(around[m])):
            if user[m][3] in sevf[around[m][j]-1] and state[around[m][j]-1][findx(sevf[around[m][j]-1],user[m][3])] == 0:  #判断本地服务器是否有存储所请求文件
                out[m][0] = around[m][j]
                out[m][1] = around[m][j]
                out[m][2] = Tf
                out[m][3] = 0
                flag[m] = 1        # 将所有能在本地处理的用户请求flag置为1
                lruf[int(out[m][1] - 1)][int(user[m][3] - 1)] = T
                weight(out[m][1] - 1, user[m][3] - 1, zf[int(user[m][3] - 1)])
                break
                #elif j == len(sever) - 1:
                #user = np.delete(user, m, axis=0)


#判断随机列表，1表示有中继，2表示有本地延迟命中，3表示有外地延迟命中，4表示获取，5表示绕过
    for m in range(len(user)):
        ran = []
        if flag[m] == 0:
            for j in range(len(sever)):                                                        #判断所有服务器是否有满足中继要求
                if user[m][3] in sevf[j] and state[j][findx(sevf[j],user[m][3])] == 0:
                    ran.append(1)
                    break
            for j in range(len(around[m])):                                                    #判断所有服务器是否有满足本地延迟命中要求
                if user[m][3] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][3])] != 0:
                    ran.append(2)
                    break
            for j in range(len(sever)):                                                        #判断所有服务器是否有满足外地延迟命中要求
                if user[m][3] in sevf[j] and j+1 not in around[m] and state[j][findx(sevf[j], user[m][3])] != 0:
                    ran.append(3)
                    break
            ran.append(4)
            mmm = len(ran)
            rand = random.randint(1,mmm)
            dec = ran[rand-1]


# 中继处理结果
            if dec == 1:
                fins = []
                b = cloud
                for j in range(len(sever)):
                    if user[m][3] in sevf[j] and state[j][findx(sevf[j], user[m][3])] == 0:  # 判断所有服务器是否有存储所请求文件
                        fins.append(j)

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
                            flag[m] = 2
                            lruf[int(out[m][1] - 1)][int(user[m][3] - 1)] = T
                            weight(out[m][1] - 1, user[m][3] - 1, out[m][3])
                        else:
                            continue
                if flag[m] == 2:
                    zjstate[out[m][1] - 1][findx(sevf[out[m][1] - 1], user[m][3])] = out[m][3]

                if flag[m] == 0:
                    ran.remove(1)
                    rand = random.randint(1,len(ran))
                    dec = ran[rand-1]


#本地延迟命中处理结果
            if dec == 2:
                for j in range(len(around[m])):
                    # 判断本地服务器是否有正在存储（fetching）所请求文件,按照算法思想，本地服务器相邻不可能存在多个同时获取，成本太高
                    if user[m][3] in sevf[around[m][j] - 1] and state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][3])] != 0:
                        out[m][0] = around[m][j]
                        out[m][1] = around[m][j]
                        out[m][2] = Tf + math.ceil(state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][3])]) // slot + 1
                        out[m][3] = state[around[m][j] - 1][findx(sevf[around[m][j] - 1], user[m][3])]
                        lruf[int(out[m][1] - 1)][int(user[m][3] - 1)] = T
                        weight(out[m][0] - 1, user[m][3] - 1, out[m][3])
                        flag[m] = 51
                        break


#外地延迟命中处理结果
            if dec == 3:
                ffes = []
                b2 = cloud
                flag2 = 0
                for j in range(len(sever)):
                    if user[m][3] in sevf[j] and j + 1 not in around[m] and state[j][findx(sevf[j], user[m][3])] != 0:
                        ffes.append(j)

                for i in range(len(ffes)):
                    for k in range(len(around[m])):
                        de2 = max(e * BFS.BFS(ffes[i], around[m][k] - 1),state[ffes[i]][findx(sevf[ffes[i]], user[m][3])])
                        if de2 <= b2:
                            b2 = de2
                            out[m][0] = around[m][k]
                            out[m][1] = ffes[i] + 1
                            out[m][2] = T + math.ceil(b2) // slot + 1
                            out[m][3] = b2
                            flag[m] = 52
                            lruf[int(out[m][1] - 1)][int(user[m][3] - 1)] = T
                            weight(out[m][1] - 1, user[m][3] - 1, out[m][3])
                        else:
                            continue
                if flag[m] == 52:
                    zjstate[out[m][1] - 1][findx(sevf[out[m][1] - 1], user[m][3])] = out[m][3]

                if flag[m] == 0:
                    ran.remove(3)
                    rand = random.randint(1, len(ran))
                    dec = ran[rand - 1]


#获取处理结果
            if dec == 4:
                cc = 0.000000001
                he = len(around[m])
                minw = random.randint(1,he)    #随机选择范围内服务器
                minflags = around[m][minw-1]
                #fuben = []
                credit = []
                #state2 =[]
                delet = []
                deletnum = []
                """
                for i in range(len(around[m])):
                    for j in range(len(sevf[around[m][i]-1])):
                        he = he + fsweight[int(around[m][i]-1)][int(sevf[around[m][i]-1][j])]
                    if minw >= he:
                        minw = he
                        minflags = around[m][i]
                """
                #weight(minflags-1,user[m][3]-1,0)
                #print(fsweight)
                #rint(minflags)
                fuben = copy.deepcopy(sevf[minflags - 1])
                fuben.append(user[m][3])
                state2 = copy.deepcopy(state[minflags - 1])
                # state2.append(fsweight[int(minflags-1)][int(user[m][3]-1)])
                state2.append(0)
                state3 = copy.deepcopy(zjstate[minflags - 1])
                state3.append(0)
                # print(fuben)
                # print(state2)
                for i in range(len(fuben) - 1):
                    if lruf[int(minflags - 1)][int(fuben[i] - 1)] == T:
                        credit.append(round(fsweight[int(minflags - 1)][int(fuben[i] - 1)] / cc, 5))
                    else:
                        x = round(fsweight[int(minflags - 1)][int(fuben[i] - 1)] / (T - lruf[int(minflags - 1)][int(fuben[i] - 1)]), 5)
                        credit.append(x)
                """
                if fsweight[int(minflags-1)][int(user[m][3]-1)] == 0:
                    credit.append(zf[int(user[m][3]-1)])
                else:
                    credit.append(fsweight[int(minflags-1)][int(user[m][3]-1)])"""
                credit.append(round(fsweight[int(minflags - 1)][int(fuben[i] - 1)] / cc, 5))
                # print(credit)
                allfetch = 0
                ii = 1
                while sizef(fuben) > sever[int(minflags - 1)][3]:

                    sorted_credit = sorted(credit)
                    mi = sorted_credit[ii - 1]
                    allmi = [i for i, value in enumerate(credit) if value == mi]
                    for i in range(len(allmi)):
                        ti = allmi[i]
                        # kk = random.randint(1,len(allmi))
                        # ti = allmi[kk-1]
                        if state2[ti] == 0 and state3[ti] == 0:
                            delet.append(fuben[ti])
                            credit.pop(ti)
                            fuben.pop(ti)
                            state2.pop(ti)
                            state3.pop(ti)
                            ii = 1
                            break
                        else:
                            if i == len(allmi) - 1:
                                ii = ii + 1

                    """
                    ttk=1
                    for i in range(len(state2)):
                        if state2[i] == 0:
                            ttk=0
                    if ttk == 1:
                        break
                    """
                # print(fuben)
                # print(state2)
                # print(credit)
                # print(delet)

                if user[m][3] in fuben:
                    while len(delet) != 0:
                        for i in range(len(sevf[minflags - 1])):
                            if sevf[minflags - 1][i] in delet:
                                delet.remove(sevf[minflags - 1][i])
                                sevf[minflags - 1].pop(i)
                                state[minflags - 1].pop(i)
                                zjstate[minflags - 1].pop(i)
                                break
                    sevf[minflags - 1].append(user[m][3])
                    state[int(minflags - 1)].append(zf[int(user[m][3] - 1)])
                    zjstate[minflags - 1].append(0)
                    out[m][0] = minflags
                    out[m][1] = minflags
                    out[m][2] = Tf + math.ceil(zf[int(user[m][3] - 1)]) // slot + 1
                    out[m][3] = zf[int(user[m][3] - 1)]
                    flag[m] = 3
                    # print(fsweight[out[m][0] - 1][int(user[m][3] - 1)])
                    lruf[int(out[m][1] - 1)][int(user[m][3] - 1)] = T
                    weight(out[m][0] - 1, user[m][3] - 1, out[m][3])
                    # print(fsweight[out[m][0] - 1][int(user[m][3] - 1)])

                if user[m][3] not in fuben or allfetch == 1:
                    dec = 5


#绕过处理结果
            if dec == 5:
                he = len(around[m])
                minw = random.randint(1, he)  # 随机选择范围内服务器
                minflags = around[m][minw - 1]
                out[m][0] = minflags
                out[m][1] = minflags
                out[m][2] = Tf + math.ceil(cloud) // slot + 1
                out[m][3] = cloud
                flag[m] = 4


#每个时隙结束对所有状态延迟时间计算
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


    sheets[Tf] = workbook.add_sheet('时刻{}'.format(Tf))
    for i in range(len(out)):
        for j in range(len(out[i])):
            sheets[Tf].write(i, j, out[i][j])
        sheets[Tf].write(i, len(out[i]), flag[i])
    workbook.save("Output LRU-MAD-Random.xls")

    for i in range(len(out)):
        if flag[m] == 0:
            print(6666)
        Alldelay = Alldelay + out[i][3]
        if flag[i] == 1 or flag[i] == 2:
            Hit = Hit + 1
        if flag[i] >= 50:
            DelayHit = DelayHit + 1

    T = T + slot

al = (T // slot) * 800
Avedelay = round(Alldelay / al, 2)
Hit = "%.2f" % (float(Hit / al) * 100) + "%"
DelayHit = "%.2f" % (float(DelayHit / al) * 100) + "%"
print("总延迟为：{}".format(Alldelay))
print("平均总延迟为：{}".format(Avedelay))
print("命中率为：{}".format(Hit))
print("延迟命中率为：{}".format(DelayHit))