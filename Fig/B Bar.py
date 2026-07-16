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
plt.subplots_adjust(left=0.145, bottom=0.128, top=0.8, right=0.95)

def out11():

	Cadle = [1985039,2478059,2965705,3446433,3935381]
	Camul = [3483904,4424482,5457614,6386521,7320350]
	LRU_MAD = [3182638,3969453,4753835,5580813,6366607]
	LRU = [12158597,17280993,22725020,29922471,36867331]
	Landlord = [15015364,21690326,29003374,37429698,47078037]
	Cala = [3404501,4266473,5076983,5992556,6798491]


	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['32000','40000','48000','56000','64000'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 1e7, 2e7, 3e7, 4e7, 5e7], ["0", "10K", "20k", "30k", "40k", "50k"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,5e7)


	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Number of Requests", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange',facecolor='white')
	plt.bar(x+width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, LRU, label='LRU', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,Landlord, label='Landlord', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	#plt.bar(x+6*width,F_PFC_HPCC, label='F-PFC+HPCC', hatch='-', width=width, edgecolor='lightcoral', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out11.pdf', dpi=400,format="pdf")
	plt.show()


def out12():

	Cadle = [62.03, 61.95, 61.79, 61.54, 61.49]
	Camul = [108.87, 110.61, 113.7, 114.05, 114.38]
	LRU_MAD = [99.46,99.24,99.04,99.66,99.48]
	LRU = [379.96, 432.02, 473.44, 534.33, 576.05]
	Landlord = [469.23, 542.26, 604.24, 668.39, 735.59]
	Cala = [106.39, 106.66, 105.77, 107.01, 106.23]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['32000','40000','48000','56000','64000'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 200, 400, 600, 800], [0, 200, 400, 600, 800], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,800)


	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Number of Requests", fontsize=fontsize_label, fontweight='bold')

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
	plt.savefig('out12.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################


def out21():

	Cadle = [3601406, 2965705, 2447734, 1933513, 1541927]
	Camul = [6426182, 5457614, 4662685, 4074654, 3611046]
	LRU_MAD = [5145370,4783321,4488601,4202975,3927428]
	LRU = [35319906, 22725020, 13574608, 5935117, 1693506]
	Landlord = [36441900, 29003374, 19608037, 9726490, 3094558]
	Cala = [5339691, 5076983, 4851161, 4626245, 4473642]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['800','1000','1200','1400','1600'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 1e7, 2e7, 3e7, 4e7], ["0", "10K", "20k", "30k", "40k"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,4e7)


	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Cache Size", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange',facecolor='white')
	plt.bar(x+width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, LRU, label='LRU', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,Landlord, label='Landlord', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	#plt.bar(x+6*width,F_PFC_HPCC, label='F-PFC+HPCC', hatch='-', width=width, edgecolor='lightcoral', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out21.pdf', dpi=400,format="pdf")
	plt.show()


def out22():

	Cadle = [75.03, 61.79, 50.99, 40.28, 32.12]
	Camul = [133.88, 113.7, 97.14, 84.89, 75.23]
	LRU_MAD = [107.2,99.65,93.51,87.56,81.82]
	LRU = [735.83, 473.44, 282.8, 123.65, 35.28]
	Landlord = [759.21, 604.24, 408.5, 202.64, 64.47]
	Cala = [111.24, 105.77, 101.07, 96.38, 93.2]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['800','1000','1200','1400','1600'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 200, 400, 600, 800], [0, 200, 400, 600, 800], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,800)


	#设置坐标轴标签
	plt.ylabel("Average Delay(ms)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Cache Size", fontsize=fontsize_label, fontweight='bold')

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
	plt.savefig('out22.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################


def out31():

	Cadle = [3945914, 3714771, 3449113, 3190010, 2965705]
	Camul = [6913710, 6615950, 6167803, 5833769, 5457614]
	LRU_MAD = [5330771,5185999,5038715,4890377,4788632]
	LRU = [43370962, 36790615, 31614596, 27023235, 22725020]
	Landlord = [62934723, 48985903, 40594946, 32446705, 29003374]
	Cala = [5482271, 5393252, 5302311, 5168664, 5076983]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['85','95','105','115','125'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 1e7, 2e7, 3e7, 4e7, 5e7, 6e7, 7e7], ["0", "10K", "20k", "30k", "40k", "50k", "60K", "70K"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,7e7)


	#设置坐标轴标签
	plt.ylabel("Total Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Number of Servers", fontsize=fontsize_label, fontweight='bold')

	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange',facecolor='white')
	plt.bar(x+width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x+2*width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x+3*width, LRU, label='LRU', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x+4*width,Landlord, label='Landlord', hatch='++', width=width, edgecolor='#3399FF', facecolor='white')
	plt.bar(x+5*width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	#plt.bar(x+6*width,F_PFC_HPCC, label='F-PFC+HPCC', hatch='-', width=width, edgecolor='lightcoral', facecolor='white')

	plt.grid(axis='both', linestyle=":")

	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out31.pdf', dpi=400,format="pdf")
	plt.show()


def out32():

	Cadle = [82.21, 77.39, 71.86, 66.46, 61.79]
	Camul = [144.04, 137.83, 128.5, 121.54, 113.7]
	LRU_MAD = [111.06,108.04,104.97,101.88,99.76]
	LRU = [903.56, 766.47, 658.64, 562.98, 473.44]
	Landlord = [1311.14, 1020.54, 845.73, 675.97, 604.24]
	Cala = [114.21, 112.36, 110.46, 107.68, 105.77]

	x = np.array([0,2,4,6,8])

	#设置刻度
	plt.xticks(x+width/2*5,['85','95','105','115','125'],fontsize=fontsize_trick, fontweight='bold')
	plt.yticks([0, 300, 600, 900, 1200, 1500], ["0", "0.3", "0.6", "0.9", "1.2", "1.5"], fontsize=fontsize_trick, fontweight='bold')
	plt.ylim(0,1500)


	#设置坐标轴标签
	plt.ylabel("Average Delay(s)", fontsize=fontsize_label, fontweight='bold')
	plt.xlabel("Number of Servers", fontsize=fontsize_label, fontweight='bold')


	plt.bar(x, Cala, label='Cala', hatch='xx', width=width, edgecolor='orange', facecolor='white')
	plt.bar(x + width, Camul, label='Camul', hatch='**', width=width, edgecolor='darkslategray', facecolor='white')
	plt.bar(x + 2 * width, LRU_MAD, label='LRU-MAD', hatch='..', width=width, edgecolor='green', facecolor='white')
	plt.bar(x + 3 * width, LRU, label='LRU', hatch='oo', width=width, edgecolor='purple', facecolor='white')
	plt.bar(x + 4 * width, Landlord, label='Landlord', hatch='++', width=width, edgecolor='#3399FF',facecolor='white')
	plt.bar(x + 5 * width, Cadle, label='Cadle', hatch='////', width=width, edgecolor='red', facecolor='white')

	plt.grid(axis='both', linestyle=":")
	#plt.text(0.05, 1.02, '1e2', transform=plt.gca().transAxes, ha='center', va='bottom', fontsize=fontsize_label,fontweight='bold')
	#设置图例
	legend = plt.legend(fontsize=fontsize_legend-2, loc="upper center", bbox_to_anchor=(0.5, 1.3),frameon=False,ncol=3)
	# 修改图例字体加粗
	for text in legend.get_texts():
		text.set_fontweight('bold')
	#保存图片
	plt.savefig('out32.pdf', dpi=400,format="pdf")
	plt.show()

########################################################################################################################

out32()

