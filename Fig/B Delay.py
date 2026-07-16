import matplotlib.pyplot as plt
from itertools import islice
import numpy as np

Type = 'incast'
workload = '60%'
distribution = 'CacheFollower'	#CacheFollower
size = 'small'	#small

#图片属性
fontsize_label = 24 	#坐标轴标签
fontsize_trick = 22 	#坐标轴刻度
fontsize_legend = 22 	#图例
width=0.25  #柱状图宽度
#图片大小
plt.rcParams['figure.figsize'] = (9.1, 6.0)
#调整图表与画布之间的间距
plt.subplots_adjust(left=0.138, bottom=0.135, top=0.8, right=0.95)

def out4():

	Cadle = [55.95, 59.01, 61.79, 64.84, 68.27]
	Camul = [108.62, 116.51, 113.7, 121.46, 115.33]
	LRU_MAD = [98.79,99.34,99.76,99.93,100.41]
	LRU = [467, 461.56, 473.44, 494.74, 495.6]
	Landlord = [601.66, 614.72, 604.24, 646.33, 611.09]
	Cala = [103.33, 104.04, 105.77, 107.45, 107.91]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['10','15','20','25','30'],fontsize=fontsize_trick, fontweight=550)
	plt.yticks([0, 200, 400, 600, 800], [0, 200, 400, 600, 800], fontsize=fontsize_trick, fontweight=550)
	plt.ylim(0,700)


	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight=550)
	plt.xlabel("Per-hop Relaying Delay(ms)", fontsize=fontsize_label, fontweight=550)

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange', facecolor='white')
	plt.bar(x + width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, LRU, label='LRU', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, Landlord, label='Landlord', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out4.pdf', dpi=400,format="pdf")
	plt.show()


def out5():

	Cadle = [57.32, 57.82, 58.41, 59.21, 60.41]
	Camul = [101.05, 121.95, 143.69, 168.37, 187.7]
	LRU_MAD = [64.93,81.69,94.14,104.42,112.61]
	LRU = [202.06, 318.8, 428.51, 530.42, 691.17]
	Landlord = [249.56, 373.01, 499.72, 679.61, 848.02]
	Cala = [102.49, 103.47, 104.44, 105.04, 106.27]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['50','70','90','110','130'],fontsize=fontsize_trick, fontweight=550)
	plt.yticks([0, 200, 400, 600, 800], [0, 200, 400, 600, 800], fontsize=fontsize_trick, fontweight=550)
	plt.ylim(0,900)


	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight=550)
	plt.xlabel("Fetching Delay(ms)", fontsize=fontsize_label, fontweight=550)

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange', facecolor='white')
	plt.bar(x + width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, LRU, label='LRU', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, Landlord, label='Landlord', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out5.pdf', dpi=400,format="pdf")
	plt.show()


def out6():

	Cadle = [56.33, 61.79, 68.13, 74.26, 80.39]
	Camul = [102.05, 113.7, 171.58, 182.34, 196.1]
	LRU_MAD = [91.45,99.76,107.9,117,123.86]
	LRU = [517.78, 473.44, 460.35, 465.84, 462.59]
	Landlord = [604.24, 604.24, 604.24, 604.24, 604.24]
	Cala = [92.96, 105.77, 119.78, 132.32, 146.02]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['130','150','170','190','210'],fontsize=fontsize_trick, fontweight=550)
	plt.yticks([0, 100, 200, 300, 400, 500, 600], [0, 100, 200, 300, 400, 500, 600], fontsize=fontsize_trick, fontweight=550)
	plt.ylim(0,650)


	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight=550)
	plt.xlabel("Bypassing Delay(ms)", fontsize=fontsize_label, fontweight=550)

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange', facecolor='white')
	plt.bar(x + width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, LRU, label='LRU', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, Landlord, label='Landlord', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out6.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################
out6()

