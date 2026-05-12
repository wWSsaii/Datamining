import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
import datetime

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
data = pd.read_excel(r'商超客户价值分析数据.xlsx', engine='openpyxl')

# 数据预处理
today = datetime.date(2023, 12, 31)
data['注册日期'] = data['注册日期'].apply(lambda x: datetime.datetime.strptime(x, '%Y-%m-%d').date())
data = data.dropna()
data['年龄'] = 2023 - data['出生年份']
data['注册天数/天'] = data['注册日期'].apply(lambda x: (today - x).days)
data.drop(['入会费用/元', '注册手续费/元'], axis=1, inplace=True)

# 剔除年龄>110的异常值
data = data[data['年龄'] < 110]

font = 20
figa = (15, 10)

# ==================== 任务1：年龄分布柱状图（5岁间隔） ====================
print("=" * 60)
print("任务1：年龄分布柱状图（5岁间隔）")
print("=" * 60)

age_bins_5 = range(0, max(data['年龄']) + 6, 5)  # 以5为间隔创建分组范围
age_groups_5 = ['{}-{}'.format(b, b + 4) for b in age_bins_5[:-1]]  # 创建分组标签
data['年龄分组5岁'] = pd.cut(data['年龄'], bins=age_bins_5, labels=age_groups_5, right=False)
age_distribution_5 = data['年龄分组5岁'].value_counts().sort_index()

print("\n5岁间隔年龄分布：")
print(age_distribution_5)
print(f"\n人数最多的年龄组：{age_distribution_5.idxmax()}，人数：{age_distribution_5.max()}")
print(f"人数最少的年龄组：{age_distribution_5.idxmin()}，人数：{age_distribution_5.min()}")

# 绘制5岁间隔柱状图
plt.figure(figsize=figa)
bars = plt.bar(age_distribution_5.index, age_distribution_5.values, color='steelblue', edgecolor='black')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{int(height)}', ha='center', va='bottom', fontsize=12)
plt.xticks(rotation=45, ha='right', fontsize=12)
plt.yticks(fontsize=12)
plt.xlabel('年龄分组', fontsize=font)
plt.ylabel('人数/人', fontsize=font)
plt.title('年龄分布柱状图（5岁间隔）', fontsize=font)
plt.tight_layout()
plt.savefig('01-年龄分布柱状图_5岁间隔.png', dpi=300, bbox_inches='tight')
plt.show()

# 同时生成10岁间隔的对比图
age_bins_10 = range(0, max(data['年龄']) + 11, 10)
age_groups_10 = ['{}-{}'.format(b, b + 9) for b in age_bins_10[:-1]]
data['年龄分组10岁'] = pd.cut(data['年龄'], bins=age_bins_10, labels=age_groups_10, right=False)
age_distribution_10 = data['年龄分组10岁'].value_counts().sort_index()

print("\n10岁间隔年龄分布：")
print(age_distribution_10)
print(f"\n人数最多的年龄组（10岁间隔）：{age_distribution_10.idxmax()}，人数：{age_distribution_10.max()}")

# 绘制10岁间隔柱状图
plt.figure(figsize=figa)
bars = plt.bar(age_distribution_10.index, age_distribution_10.values, color='coral', edgecolor='black')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{int(height)}', ha='center', va='bottom', fontsize=12)
plt.xticks(rotation=45, ha='right', fontsize=12)
plt.yticks(fontsize=12)
plt.xlabel('年龄分组', fontsize=font)
plt.ylabel('人数/人', fontsize=font)
plt.title('年龄分布柱状图（10岁间隔）', fontsize=font)
plt.tight_layout()
plt.savefig('01-年龄分布柱状图_10岁间隔.png', dpi=300, bbox_inches='tight')
plt.show()

# ==================== 任务2：相关性热力图（显示相关系数） ====================
print("\n" + "=" * 60)
print("任务2：相关性热力图（显示相关系数）")
print("=" * 60)

corcols = ['年龄', '年收入/元', '注册天数/天', '距上次消费天数/天',
           '酒类消费/元', '水果消费/元', '肉类消费/元', '鱼类消费/元', '糖果消费/元', '黄金消费/元',
           '折扣购买次数/次', '网站购买次数/次', 'APP购买次数/次', '商店购买次数/次',
           '上月网站访问次数/次']
corr_matrix = data[corcols].corr()

# 找出与"距上次消费天数/天"相关性最强的变量
target_col = '距上次消费天数/天'
correlations = corr_matrix[target_col].drop(target_col)  # 排除自身
strongest_corr_var = correlations.abs().idxmax()
strongest_corr_value = correlations[strongest_corr_var]

print(f"\n与'{target_col}'相关性最强的变量：{strongest_corr_var}")
print(f"相关系数：{strongest_corr_value:.4f}")
print(f"相关方向：{'正相关' if strongest_corr_value > 0 else '负相关'}")

print("\n各变量与'距上次消费天数/天'的相关系数：")
print(correlations.sort_values(key=abs, ascending=False))

# 绘制热力图（显示相关系数）
colors = [(1, 1, 1), (0, 0, 0.5)]
cmap = LinearSegmentedColormap.from_list('my_cmap', colors)

plt.figure(figsize=(16, 12))
sns.heatmap(corr_matrix, cmap=cmap, annot=True, fmt=".2f", annot_kws={"size": 10},
            square=True, linewidths=0.5, cbar_kws={"shrink": 0.8})
plt.tick_params(axis='both', which='major', labelsize=12)
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.title('相关性热力图（显示相关系数）', fontsize=font)
plt.tight_layout()
plt.savefig('09-相关性热力图_显示系数.png', dpi=300, bbox_inches='tight')
plt.show()

print("\n所有图表已生成完毕！")
