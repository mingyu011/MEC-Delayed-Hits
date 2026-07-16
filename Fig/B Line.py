import matplotlib.pyplot as plt
from itertools import islice
import random

# 图片属性
fontsize_label = 24  # 坐标轴标签
fontsize_trick = 22  # 坐标轴刻度
fontsize_legend = 22  # 图例
lw = 3  # 线条的宽度

# 图片大小
plt.rcParams['figure.figsize'] = (9.1, 6.0)
# plt.ylim(-1e8,2e10)
# 调整图表与画布之间的间距
# plt.subplots_adjust(left=0.15, bottom=0.15, right=0.9, top=0.86, wspace=0.2, hspace=0.2)
plt.subplots_adjust(left=0.138, bottom=0.128, top=0.8, right=0.95)

def out13():

    X = [1, 2, 3, 4, 5]
    Cadle = [62.58, 63.57, 64.33, 64.96, 65.32]
    Camul = [15.55, 15.34, 14.72, 14.31, 14.81]
    LRU_MAD = [9.93, 10.14, 10.16, 9.94, 10.15]
    LRU = [36.37, 37.93, 41.28, 41.49, 38.09]
    Landlord = [34.37, 33.48, 32.60, 31.63, 30.89]
    Cala = [28.95, 29.38, 30.43, 29.94, 30.65]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], [32000, 40000, 48000, 56000, 64000], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Number of Requests", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Cala, label='Cala', linewidth=lw, color='orange', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Camul, label='Camul', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU_MAD, label='LRU-MAD', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU, label='LRU', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Landlord, label='Landlord', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadle, label='Cadle', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

    # 设置图例
    legend = plt.legend(fontsize=fontsize_legend - 2, loc="upper center", bbox_to_anchor=(0.5, 1.28), frameon=False, ncol=3)
    # 修改图例字体加粗
    for text in legend.get_texts():
        text.set_fontweight('bold')

    plt.savefig("out13.pdf", dpi=400, format="pdf")
    plt.show()


def out14():

    X = [1, 2, 3, 4, 5]
    Cadle = [5.42, 4.33, 3.61, 3.10, 2.71]
    Camul = [28.93, 28.04, 27.69, 27.88, 27.00]
    LRU_MAD = [22.82, 22.70, 22.70, 22.52, 22.42]
    LRU = [13.52, 11.84, 10.02, 9.14, 9.97]
    Landlord = [10.14, 8.67, 7.74, 7.13, 6.60]
    Cala = [2.81, 2.25, 1.95, 1.56, 1.38]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], [32000, 40000, 48000, 56000, 64000], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks([0, 10, 20, 30, 40], ['0','10','20','30','40'],fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 40)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Number of Requests", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Cala, label='Cala', linewidth=lw, color='orange', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Camul, label='Camul', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU_MAD, label='LRU-MAD', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU, label='LRU', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Landlord, label='Landlord', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadle, label='Cadle', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

    # 设置图例
    legend = plt.legend(fontsize=fontsize_legend - 2, loc="upper center", bbox_to_anchor=(0.5, 1.28), frameon=False, ncol=3)
    # 修改图例字体加粗
    for text in legend.get_texts():
        text.set_fontweight('bold')

    plt.savefig("out14.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################


def out23():

    X = [1, 2, 3, 4, 5]
    Cadle = [54.39, 64.33, 72.31, 80.15, 86.38]
    Camul = [6.67, 14.72, 22.65, 30.97, 38.05]
    LRU_MAD = [7.89, 10.01, 11.41, 13.44, 15.90]
    LRU = [29.42, 41.28, 52.93, 65.79, 81.59]
    Landlord = [20.36, 32.60, 49.23, 65.88, 81.74]
    Cala = [26.57, 30.43, 33.69, 36.69, 38.93]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['800','1000','1200','1400','1600'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Cache Size", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Cala, label='Cala', linewidth=lw, color='orange', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Camul, label='Camul', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU_MAD, label='LRU-MAD', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU, label='LRU', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Landlord, label='Landlord', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadle, label='Cadle', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

    # 设置图例
    legend = plt.legend(fontsize=fontsize_legend - 2, loc="upper center", bbox_to_anchor=(0.5, 1.28), frameon=False, ncol=3)
    # 修改图例字体加粗
    for text in legend.get_texts():
        text.set_fontweight('bold')

    plt.savefig("out23.pdf", dpi=400, format="pdf")
    plt.show()


def out24():

    X = [1, 2, 3, 4, 5]
    Cadle = [3.47, 3.61, 3.94, 4.22, 4.19]
    Camul = [24.07, 27.69, 29.83, 28.29, 27.69]
    LRU_MAD = [20.45, 22.61, 24.36, 25.27, 26.04]
    LRU = [9.10, 10.02, 11.21, 11.49, 10.31]
    Landlord = [7.69, 7.74, 7.75, 7.19, 6.35]
    Cala = [1.87, 1.95, 1.94, 2.19, 2.31]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['800','1000','1200','1400','1600'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks([0, 10, 20, 30, 40], ['0','10','20','30','40'],fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 40)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Cache Size", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Cala, label='Cala', linewidth=lw, color='orange', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Camul, label='Camul', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU_MAD, label='LRU-MAD', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU, label='LRU', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Landlord, label='Landlord', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadle, label='Cadle', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

    # 设置图例
    legend = plt.legend(fontsize=fontsize_legend - 2, loc="upper center", bbox_to_anchor=(0.5, 1.28), frameon=False, ncol=3)
    # 修改图例字体加粗
    for text in legend.get_texts():
        text.set_fontweight('bold')

    plt.savefig("out24.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################


def out33():

    X = [1, 2, 3, 4, 5]
    Cadle = [49.49, 52.92, 56.94, 60.86, 64.33]
    Camul = [4.98, 6.47, 8.76, 11.01, 14.72]
    LRU_MAD = [7.32, 7.73, 8.59, 9.24, 9.87]
    LRU = [21.21, 25.14, 31.67, 35.55, 41.28]
    Landlord = [14.54, 17.95, 21.36, 26.48, 32.60]
    Cala = [24.71, 25.97, 27.06, 29.14, 30.43]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['85','95','105','115','125'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks(fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 100)

    # 设置坐标轴标签
    plt.ylabel("Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Number of Servers", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Cala, label='Cala', linewidth=lw, color='orange', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Camul, label='Camul', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU_MAD, label='LRU-MAD', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU, label='LRU', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Landlord, label='Landlord', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadle, label='Cadle', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

    # 设置图例
    legend = plt.legend(fontsize=fontsize_legend - 2, loc="upper center", bbox_to_anchor=(0.5, 1.28), frameon=False, ncol=3)
    # 修改图例字体加粗
    for text in legend.get_texts():
        text.set_fontweight('bold')

    plt.savefig("out33.pdf", dpi=400, format="pdf")
    plt.show()


def out34():

    X = [1, 2, 3, 4, 5]
    Cadle = [3.15, 3.26, 3.39, 3.56, 3.61]
    Camul = [19.56, 21.93, 24.09, 26.05, 27.69]
    LRU_MAD = [19.02, 20.33, 20.99, 22.09, 22.61]
    LRU = [9.36, 10.04, 9.81, 10.21, 10.02]
    Landlord = [6.33, 6.84, 7.49, 7.81, 7.74]
    Cala = [1.64, 1.67, 1.97, 1.86, 1.95]

    # 设置坐标轴刻度
    plt.xticks([1, 2, 3, 4, 5], ['85','95','105','115','125'], fontsize=fontsize_trick, fontweight='bold')
    plt.yticks([0, 10, 20, 30, 40], ['0','10','20','30','40'], fontsize=fontsize_trick, fontweight='bold')
    plt.ylim(0, 40)

    # 设置坐标轴标签
    plt.ylabel("Delay Hit Ratio(%)", fontsize=fontsize_label, fontweight='bold')
    plt.xlabel("Number of Servers", fontsize=fontsize_label, fontweight='bold')

    # 设置参考线
    plt.grid(axis='both', linestyle=":")

    plt.plot(X, Cala, label='Cala', linewidth=lw, color='orange', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Camul, label='Camul', linewidth=lw, color='darkslategray', marker='s', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU_MAD, label='LRU-MAD', linewidth=lw, color='green', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, LRU, label='LRU', linewidth=lw, color='purple', marker='^', markersize=9, markerfacecolor='White')
    plt.plot(X, Landlord, label='Landlord', linewidth=lw, color='#3399FF', marker='d', markersize=9, markerfacecolor='White')
    plt.plot(X, Cadle, label='Cadle', linewidth=lw, color='red', marker='o', markersize=9, markerfacecolor='White')

    # 设置图例
    legend = plt.legend(fontsize=fontsize_legend - 2, loc="upper center", bbox_to_anchor=(0.5, 1.28), frameon=False, ncol=3)
    # 修改图例字体加粗
    for text in legend.get_texts():
        text.set_fontweight('bold')

    plt.savefig("out34.pdf", dpi=400, format="pdf")
    plt.show()


##########################################################################################################################

out33()



