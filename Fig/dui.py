import matplotlib.pyplot as plt
from itertools import islice
import numpy as np

Type = 'incast'
workload = '60%'
distribution = 'CacheFollower'	#CacheFollower
size = 'small'	#small

#图片属性
fontsize_label = 32 	#坐标轴标签
fontsize_trick = 24 	#坐标轴刻度
fontsize_legend = 20 	#图例
width=0.2  #柱状图宽度
#图片大小
plt.rcParams['figure.figsize'] = (10.0, 6.0)
#调整图表与画布之间的间距
plt.subplots_adjust(left=0.18, bottom=0.08, top=0.8)

def out1():

	Cop = [62.58, 63.57, 64.33, 64.96, 65.32]
	Camul = [15.55, 15.34, 14.72, 14.31, 14.81]
	MAD = [49.97, 50.64, 51.01, 51.29, 51.62]
	LRU = [36.37, 37.93, 41.28, 41.49, 38.09]
	No_bypassing = [34.37, 33.48, 32.60, 31.63, 30.89]
	Cala_Random = [28.95, 29.38, 30.43, 29.94, 30.65]

	Cop1 = [5.42, 4.33, 3.61, 3.10, 2.71]
	Camul1 = [28.93, 28.04, 27.69, 27.88, 27.00]
	MAD1 = [13.86, 13.35, 12.97, 12.72, 12.58]
	LRU1 = [13.52, 11.84, 10.02, 9.14, 9.97]
	No_bypassing1 = [10.14, 8.67, 7.74, 7.13, 6.60]
	Cala_Random1 = [2.81, 2.25, 1.95, 1.56, 1.38]

	Cop2 = [32.00, 32.10, 32.06, 31.94, 31.97]
	Camul2 = [55.52, 56.62, 57.59, 57.81, 58.19]
	MAD2 = [36.17, 36.01, 36.02, 35.99, 35.80]
	LRU2 = [50.11, 50.23, 48.70, 49.37, 51.94]
	No_bypassing2 = [55.49, 57.85, 59.66, 61.24, 62.51]
	Cala_Random2 = [68.24, 68.37, 67.62, 68.50, 67.97]

	Cop3 = [i + j for i, j in zip(Cop1, Cop2)]
	Camul3 = [i + j for i, j in zip(Camul1, Camul2)]
	MAD3 = [i + j for i, j in zip(MAD1, MAD2)]
	LRU3 = [i + j for i, j in zip(LRU1, LRU2)]
	No_bypassing3 = [i + j for i, j in zip(No_bypassing1, No_bypassing2)]
	Cala_Random3 = [i + j for i, j in zip(Cala_Random1, Cala_Random2)]

	x = np.array([0, 2, 4, 6, 8])

	# 设置刻度
	plt.xticks(x + width / 2 * 5, ['40', '50', '60', '70', '80'], fontsize=fontsize_trick)
	plt.yticks([0, 20, 40, 60, 80, 100], [0, 20, 40, 60, 80, 100], fontsize=fontsize_trick)
	plt.ylim(0, 100)

	#设置坐标轴标签
	plt.ylabel("Total Delay(ms)", fontsize=fontsize_label)
	plt.xlabel("Slot", fontsize=fontsize_label)

	plt.bar(x, Cop2, hatch='////', width=width, edgecolor='red', facecolor='white')
	plt.bar(x + width, Camul2, hatch='****', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, MAD2, hatch='....', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, LRU2, hatch='oooo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, No_bypassing2, hatch='++++', width=width, edgecolor='blue',facecolor='white')
	plt.bar(x + 5 * width, Cala_Random2, hatch='xxxx', width=width, edgecolor='orange',facecolor='white')

	plt.bar(x, Cop1, hatch='////////', width=width, edgecolor='red', facecolor='white', bottom=Cop2)
	plt.bar(x + width, Camul1, hatch='********', width=width, edgecolor='darkslategray', facecolor='white',bottom=Camul2)
	plt.bar(x + 2 * width, MAD1, hatch='........', width=width, edgecolor='green', facecolor='white', bottom=MAD2)
	plt.bar(x + 3 * width, LRU1, hatch='oooooooo', width=width, edgecolor='purple', facecolor='white', bottom=LRU2)
	plt.bar(x + 4 * width, No_bypassing1, hatch='++++++++', width=width, edgecolor='blue',facecolor='white', bottom=No_bypassing2)
	plt.bar(x + 5 * width, Cala_Random1, hatch='xxxxxxxx', width=width, edgecolor='orange',facecolor='white', bottom=Cala_Random2)

	plt.bar(x,Cop, label='Cop', hatch='////////////', width=width, edgecolor='red', facecolor='white',bottom=Cop3)
	plt.bar(x+width,Camul, label='Camul', hatch='************', width=width, edgecolor='darkslategray', facecolor='white',bottom=Camul3)
	plt.bar(x+2*width, MAD, label='MAD', hatch='............', width=width, edgecolor='green', facecolor='white',bottom=MAD3)
	plt.bar(x+3*width, LRU, label='LRU', hatch='oooooooooooo', width=width, edgecolor='purple', facecolor='white',bottom=LRU3)
	plt.bar(x+4*width,No_bypassing, label='No_bypassing', hatch='++++++++++++', width=width, edgecolor='blue', facecolor='white',bottom=No_bypassing3)
	plt.bar(x+5*width,Cala_Random, label='Cala_Random', hatch='xxxxxxxxxxxx', width=width, edgecolor='orange', facecolor='white',bottom=Cala_Random3)

	plt.grid(axis='both', linestyle=":")

	#设置图例
	plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	#保存图片
	plt.savefig('out10.pdf', dpi=400,format="pdf")
	plt.show()



########################################################################################################################
out1()

