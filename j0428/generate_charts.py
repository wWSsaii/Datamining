#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import re
import math
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import FancyBboxPatch

warnings.filterwarnings('ignore')

OUTPUT_DIR = r'd:\桌面\数据挖掘\j0428\report_images'
BASE_DIR = r'd:\桌面\数据挖掘\j0428'
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams.update({'font.size': 13})

print('=' * 60)
print('  报告图表生成脚本')
print('=' * 60)

# ============================================================
# 3. 读取数据文件
# ============================================================
print('\n[1/5] 正在读取数据文件...')
try:
    house = pd.read_csv(os.path.join(BASE_DIR, 'houses.csv'), encoding='gbk')
except (UnicodeDecodeError, UnicodeError):
    house = pd.read_csv(os.path.join(BASE_DIR, 'houses.csv'))

metro = pd.read_csv(os.path.join(BASE_DIR, 'metro.csv'), encoding='utf-8')
house_cleaned2 = pd.read_csv(os.path.join(BASE_DIR, 'house_cleaned2.csv'), encoding='gbk')
print(f'  houses.csv: {house.shape}')
print(f'  metro.csv: {metro.shape}')
print(f'  house_cleaned2.csv: {house_cleaned2.shape}')

# ============================================================
# 4. 数据预处理
# ============================================================
print('\n[2/5] 正在执行数据预处理...')

house_copy = house.copy()
dup_count = house_copy.duplicated().sum()
print(f'  重复值: {dup_count}')
house_copy.drop_duplicates(inplace=True)

house_before = house_copy.copy()

house_copy = house_copy.drop(house_copy[house_copy['最高楼层数'] == 0].index)
house_copy = house_copy[house_copy['最高楼层数'].notna()]

aa = house_copy[(house_copy['楼层'] != 'H') & (house_copy['楼层'] != 'M') & (house_copy['楼层'] != 'L')].copy()
aa['楼层'] = aa['楼层'].astype(float)
aa['最高楼层数'] = aa['最高楼层数'].astype(float)
aa['one_third'] = aa['最高楼层数'] / 3
aa['two_third'] = aa['最高楼层数'] * 2 / 3


def change_value(row):
    if row['楼层'] <= row['one_third']:
        return 'L'
    elif row['楼层'] <= row['two_third']:
        return 'M'
    else:
        return 'H'


aa['楼层'] = aa.apply(change_value, axis=1)
house_copy.loc[aa.index, '楼层'] = aa['楼层']

house_copy = house_copy.drop(house_copy[house_copy['房屋面积/平方米'] < 5].index)


def OutlierDetection(df, col):
    u = df[col].mean()
    std = df[col].std()
    error = df[np.abs(df[col] - u) > 3 * std]
    data_c = df[np.abs(df[col] - u) <= 3 * std]
    return error, data_c


_, data_c = OutlierDetection(house_copy, '租房价格/元')
_, data_c1 = OutlierDetection(data_c, '房屋面积/平方米')
_, data_c2 = OutlierDetection(data_c1, '每平方米租金价格/（元/平方米）')
_, data_c3 = OutlierDetection(data_c2, '最高楼层数')
house1 = data_c3

house1 = house1.dropna(axis=0, how='any')
print(f'  清洗后: {house1.shape[0]} 行')

house_after = house1.copy()

# 地理位置度分秒转十进制度
house2 = house1.copy()
names = ['行政区', '租房类型', '房屋面积/平方米', '租房价格/元', '每平方米租金价格/（元/平方米）',
         '楼层', '最高楼层数', '是否有电梯', '社区ID', '地理位置', '纬度', '经度']
house2 = pd.concat([house2, house2['地理位置'].str.split(',', expand=True)], axis=1)
house2.columns = names
house2['纬度'] = house2['纬度'].apply(lambda x: x[0:3] + 'd' + x[3:])
house2['经度'] = house2['经度'].apply(lambda x: x[0:4] + 'd' + x[4:])
house2 = house2.drop('地理位置', axis=1)


def to_degrees(s):
    arr = re.findall(r'\d+', s)
    angle = math.radians(int(arr[0])) + math.radians(int(arr[1]) / 60) + math.radians(int(arr[2]) / 3600)
    return math.degrees(angle)


house2['经度'] = house2['经度'].apply(lambda x: to_degrees(x))
house2['纬度'] = house2['纬度'].apply(lambda x: to_degrees(x))

house2 = house2.reset_index().drop('index', axis=1)
house2['经纬度'] = pd.DataFrame({'经纬度': [[house2['纬度'][i], house2['经度'][i]]
                                           for i in range(len(house2))]})
house2['经纬度'] = house2['经纬度'].apply(lambda x: tuple(x))

# Metro数据处理
names_m = ['线路代码', '车站代码', '地理位置', '纬度', '经度']
metro1 = pd.concat([metro, metro['Geometry'].str.split(',', expand=True)], axis=1)
metro1.columns = names_m
metro1['纬度'] = metro1['纬度'].apply(lambda x: x[0:3] + 'd' + x[3:])
metro1['经度'] = metro1['经度'].apply(lambda x: x[0:4] + 'd' + x[4:])
metro1 = metro1.drop('地理位置', axis=1)
metro1['经度'] = metro1['经度'].apply(lambda x: to_degrees(x))
metro1['纬度'] = metro1['纬度'].apply(lambda x: to_degrees(x))
metro1['经纬度'] = pd.DataFrame({'经纬度': [[metro1['纬度'][i], metro1['经度'][i]]
                                           for i in range(len(metro1))]})
metro1['经纬度'] = metro1['经纬度'].apply(lambda x: tuple(x))

# 计算到最近地铁站距离（向量化加速）
print('  正在计算到最近地铁站距离...')


def compute_nearest_distances(h_lats, h_lons, m_lats, m_lons):
    R = 6371.0
    lat1 = np.radians(h_lats)[:, np.newaxis]
    lon1 = np.radians(h_lons)[:, np.newaxis]
    lat2 = np.radians(m_lats)[np.newaxis, :]
    lon2 = np.radians(m_lons)[np.newaxis, :]
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    c = 2 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))
    dist_matrix = R * c
    nearest_idx = np.argmin(dist_matrix, axis=1)
    nearest_dist = dist_matrix[np.arange(len(h_lats)), nearest_idx]
    return nearest_dist, nearest_idx


house_lats = house2['纬度'].values
house_lons = house2['经度'].values
metro_lats = metro1['纬度'].values
metro_lons = metro1['经度'].values

nearest_dist, nearest_idx = compute_nearest_distances(house_lats, house_lons, metro_lats, metro_lons)
subway_locations = metro1['经纬度'].tolist()
nearest_subways = [subway_locations[i] for i in nearest_idx]

house2[['distance', '地理位置']] = pd.DataFrame({'distance': nearest_dist,
                                                '地理位置': nearest_subways})
house2['纬度'] = house2['地理位置'].apply(lambda x: x[0])
house2['经度'] = house2['地理位置'].apply(lambda x: x[1])

print(f'  距离计算完成，平均最近距离: {house2["distance"].mean():.2f} km')


def change_name2(row):
    if row['是否有电梯'] == 1.0:
        return '有电梯'
    else:
        return '无电梯'


house2['是否有电梯'] = house2.apply(change_name2, axis=1)

house_new = pd.merge(house2, metro1, on=['纬度', '经度'], how='left')
house_new = house_new.drop(['经纬度_x', '经纬度_y', '地理位置', '车站代码', '纬度', '经度'],
                           axis=1, errors='ignore')

house_new['distance_level'] = pd.cut(house_new['distance'], bins=[0, 1, 2, 3, np.inf],
                                     include_lowest=True, right=False,
                                     labels=['0-1km', '1-2km', '2-3km', '3km+'])
house_new['square_level'] = pd.cut(house_new['房屋面积/平方米'],
                                   bins=[0, 30, 60, 90, 120, 150, 300],
                                   include_lowest=True, right=False,
                                   labels=['0-30', '30-60', '60-90', '90-120', '120-150', '150+'])
house_new['floor_level'] = pd.cut(house_new['最高楼层数'],
                                  bins=[0, 10, 20, 30, 60],
                                  include_lowest=True, right=False,
                                  labels=['1-10', '10-20', '20-30', '30+'])

print(f'  house_new: {house_new.shape[0]} 行, {house_new.shape[1]} 列')

# 为house_cleaned2计算地铁距离（用于作业图表）
print('  正在为house_cleaned2计算地铁距离...')


def dms_to_decimal(coord_str):
    nums = re.findall(r'(\d+\.?\d*)', str(coord_str))
    if len(nums) < 3:
        return np.nan
    deg, minute, sec = map(float, nums[:3])
    decimal = deg + minute / 60.0 + sec / 3600.0
    return decimal


hc2 = house_cleaned2.copy()
hc2[['纬度_str', '经度_str']] = hc2['地理位置'].str.split(',', expand=True)
hc2['纬度'] = hc2['纬度_str'].apply(dms_to_decimal)
hc2['经度'] = hc2['经度_str'].apply(dms_to_decimal)
hc2 = hc2.dropna(subset=['纬度', '经度']).reset_index(drop=True)

hc2_dist, _ = compute_nearest_distances(hc2['纬度'].values, hc2['经度'].values,
                                        metro_lats, metro_lons)
hc2['distance'] = hc2_dist
hc2['distance_level'] = pd.cut(hc2['distance'], bins=[0, 1, 2, 3, np.inf],
                               include_lowest=True, right=False,
                               labels=['0-1km', '1-2km', '2-3km', '3km+'])

hc2['是否有电梯_label'] = hc2['是否有电梯'].replace({1.0: '有电梯', 0.0: '无电梯'})

print(f'  house_cleaned2距离计算完成')

# ============================================================
# 5. 生成图表
# ============================================================
print('\n[3/5] 正在生成图表...')

boxplotlist = ['房屋面积/平方米', '租房价格/元', '每平方米租金价格/（元/平方米）', '最高楼层数']
colors = ['#4E79A7', '#A0CBE8', '#F28E2B', '#FFBE7D', '#59A14F', '#8CD17D', '#B6992D',
          '#F1CE63', '#499894', '#86BCB6', '#E15759', '#E19D9A']

# ---------- 图表1: 数据预处理前箱线图 ----------
print('  图表1: 数据预处理前箱线图')
fig = plt.figure(dpi=150, figsize=(15, 5))
plt.subplots_adjust(wspace=0.5, hspace=0.5)
for i in range(1, len(boxplotlist) + 1):
    plt.subplot(2, 2, i)
    sns.boxplot(house_before[boxplotlist[i - 1]], orient='h')
    plt.title(boxplotlist[i - 1])
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_01_boxplot_before.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表2: 数据预处理后箱线图 ----------
print('  图表2: 数据预处理后箱线图')
fig = plt.figure(dpi=150, figsize=(15, 5))
plt.subplots_adjust(wspace=0.5, hspace=0.5)
for i in range(1, len(boxplotlist) + 1):
    plt.subplot(2, 2, i)
    sns.boxplot(house_after[boxplotlist[i - 1]], orient='h')
    plt.title(boxplotlist[i - 1])
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_02_boxplot_after.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表3: 租金分布直方图 ----------
print('  图表3: 租金分布直方图')
plt.figure(dpi=150, figsize=(16, 12))
plt.subplot(3, 1, 1)
house_new['租房价格/元'].hist(grid=False, bins=100, facecolor='dodgerblue', edgecolor='black')
plt.title('某市住房租金分布情况')
plt.xlabel('租金/元')
plt.ylabel('频数')

plt.subplot(3, 1, 2)
house_new[house_new['租房类型'] == 'Whole']['租房价格/元'].hist(
    grid=False, bins=100, facecolor='dodgerblue', edgecolor='black')
plt.title('整租房屋租金分布情况')
plt.xlabel('租金/元')
plt.ylabel('频数')

plt.subplot(3, 1, 3)
house_new[house_new['租房类型'] == 'Shared']['租房价格/元'].hist(
    grid=False, bins=100, facecolor='dodgerblue', edgecolor='black')
plt.title('合租房屋租金分布情况')
plt.xlabel('租金/元')
plt.ylabel('频数')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_03_rent_distribution.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表4: 行政区 ----------
print('  图表4: 行政区')
plt.figure(dpi=150, figsize=(16, 8))

plt.subplot(1, 2, 1)
house_new['行政区'].value_counts().plot.pie(
    explode=(0, 0, 0, 0, 0, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2),
    autopct='%1.1f%%', pctdistance=0.8, textprops={'fontsize': 12})
plt.ylabel('')
plt.title('不同行政区住房数量')

temp = pd.DataFrame(house_new.groupby('行政区')['租房价格/元'].mean()).reset_index().sort_values(
    by='租房价格/元')
plt.subplot(1, 2, 2)
ax = sns.barplot(x='行政区', y='租房价格/元', data=temp)
for p in ax.patches:
    height = round(p.get_height(), 1)
    ax.text(p.get_x() + p.get_width() / 2, height, height, ha='center')
plt.title('不同行政区房屋租金分布情况')
plt.ylabel('租金/元')
plt.xlabel('行政区')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_04_district.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表5: 地铁距离与租金 ----------
print('  图表5: 地铁距离与租金')
plt.figure(dpi=150, figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.rcParams.update({'font.size': 10})
price_distance = house_new[['租房价格/元', 'distance']]
plt.scatter(price_distance['distance'], price_distance['租房价格/元'],
            marker='.', color='#4E79A7')
plt.title('租金&离地铁最近距离')
plt.ylabel('租金/元')
plt.xlabel('距离/km')

plt.subplot(1, 2, 2)
pd.value_counts(house_new['distance_level']).plot.pie(
    explode=(0, 0.2, 0.2, 0.2),
    autopct='%1.1f%%',
    textprops={'color': 'black', 'fontsize': 12},
    counterclock=False)
plt.ylabel('')
plt.title('不同地铁距离房屋数量')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_05_metro_distance.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表6: 地铁距离等级与租金箱线图 ----------
print('  图表6: 地铁距离等级与租金箱线图')
plt.figure(dpi=150)
sns.boxplot(x='distance_level', y='租房价格/元', data=house_new, palette=colors)
plt.title('地铁距离&租金分布')
plt.ylabel('租金/元')
plt.xlabel('地铁距离/km')
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_06_metro_boxplot.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表7: 房屋面积与租金 ----------
print('  图表7: 房屋面积与租金')
plt.figure(dpi=150, figsize=(10, 5))

plt.subplot(1, 2, 1)
pd.value_counts(house_new['square_level']).plot.pie(
    explode=(0, 0, 0, 0.2, 0.2, 0.2),
    autopct='%1.1f%%',
    textprops={'color': 'black', 'fontsize': 12},
    counterclock=False)
plt.ylabel('')
plt.title('不同面积房屋数量')

plt.subplot(1, 2, 2)
sns.boxplot(x='square_level', y='租房价格/元', data=house_new)
plt.title('房屋面积&租金分布')
plt.ylabel('租金/元')
plt.xlabel('房屋面积/平方米')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_07_area.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表8: 不同行政区房屋面积的租金分布箱线图 ----------
print('  图表8: 不同行政区房屋面积的租金分布箱线图')
plt.figure(dpi=150, figsize=(18, 6))
sns.boxplot(x='行政区', y='租房价格/元', hue='square_level', data=house_new)
plt.title('不同行政区房屋面积的租金分布')
plt.ylabel('租金/元')
plt.xlabel('行政区')
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_08_district_area.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表9: 租房类型与租金 ----------
print('  图表9: 租房类型与租金')
plt.figure(dpi=150, figsize=(10, 5))

plt.subplot(1, 2, 1)
house_new['租房类型'].value_counts().plot.pie(
    explode=(0, 0.3), autopct='%1.1f%%', pctdistance=0.8, textprops={'fontsize': 12})
plt.ylabel('')
plt.title('不同租房类型住房数量')

plt.subplot(1, 2, 2)
dt_rent = house_new[['租房类型', '租房价格/元']].sort_values(by=['租房类型'])
sns.boxplot(x='租房类型', y='租房价格/元', data=dt_rent, linewidth=0.5)
plt.ylabel('租金/元')
plt.xlabel('')
plt.title('租房类型&租金分布')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_09_rental_type.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表10: 楼层位置与租金 ----------
print('  图表10: 楼层位置与租金')
plt.figure(dpi=150, figsize=(10, 5))

plt.subplot(1, 2, 1)
house_new['楼层'].value_counts().plot.pie(
    explode=(0, 0, 0.2), autopct='%1.1f%%', textprops={'fontsize': 10})
plt.ylabel('')
plt.title('不同楼层位置租屋数量')

plt.subplot(1, 2, 2)
temp = house_new[['楼层', '租房价格/元']].sort_values(by=['楼层'])
sns.boxplot(x='楼层', y='租房价格/元', data=temp, linewidth=0.5)
plt.ylabel('租金/元')
plt.xlabel('')
plt.title('楼层位置&租金分布')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_10_floor.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表11: 有无电梯与租金 ----------
print('  图表11: 有无电梯与租金')
plt.figure(dpi=150, figsize=(10, 5))

plt.subplot(1, 2, 1)
house_new['是否有电梯'].value_counts().plot.pie(
    labels=['有', '无'], explode=(0, 0.2),
    autopct='%1.1f%%', textprops={'fontsize': 10})
plt.ylabel('')
plt.title('有无电梯租屋数量')

plt.subplot(1, 2, 2)
temp = house_new[['是否有电梯', '租房价格/元']].sort_values(by=['是否有电梯'], ascending=False)
sns.boxplot(x='是否有电梯', y='租房价格/元', data=temp, linewidth=0.5)
plt.xlabel('')
plt.ylabel('租金/元')
plt.title('有无电梯&租金分布')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_11_elevator.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表12: 最高楼层与租金 ----------
print('  图表12: 最高楼层与租金')
plt.figure(dpi=150, figsize=(10, 5))

plt.subplot(1, 2, 1)
pd.value_counts(house_new['floor_level']).plot.pie(
    explode=(0.2, 0, 0, 0),
    autopct='%1.1f%%',
    textprops={'color': 'black', 'fontsize': 12},
    counterclock=False)
plt.ylabel('')
plt.title('房屋最高楼层分布数量')

plt.subplot(1, 2, 2)
sns.boxplot(x='floor_level', y='租房价格/元', data=house_new)
plt.title('房屋最高楼层&租金分布')
plt.ylabel('租金/元')
plt.xlabel('楼层')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_12_max_floor.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表13: 作业2-地铁距离等级（基于house_cleaned2） ----------
print('  图表13: 作业2-地铁距离等级')
fig, axes = plt.subplots(1, 2, figsize=(16, 6), dpi=150)

count_by_level = hc2['distance_level'].value_counts().sort_index()
count_by_level.plot.pie(
    explode=(0, 0.05, 0.05, 0.05),
    autopct='%1.1f%%',
    textprops={'fontsize': 11},
    startangle=140,
    colors=['#4E79A7', '#A0CBE8', '#F28E2B', '#FFBE7D'],
    ax=axes[0])
axes[0].set_ylabel('')
axes[0].set_title('不同距离等级房屋数量占比')

sns.boxplot(x='distance_level', y='租房价格/元', data=hc2,
            order=['0-1km', '1-2km', '2-3km', '3km+'],
            palette='Set2', ax=axes[1])
axes[1].set_xlabel('距离等级')
axes[1].set_ylabel('租金/元')
axes[1].set_title('不同距离等级租金分布')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_13_homework_metro.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表14: 作业3-四合一组合图（基于house_cleaned2） ----------
print('  图表14: 作业3-四合一组合图')
fig, axes = plt.subplots(2, 2, figsize=(14, 10), dpi=150)

avg_rent = hc2.groupby('行政区')['租房价格/元'].mean().sort_values(
    ascending=False).reset_index()
sns.barplot(x='行政区', y='租房价格/元', data=avg_rent, ax=axes[0, 0], palette='Blues_d')
for p in axes[0, 0].patches:
    height = p.get_height()
    axes[0, 0].annotate(f'{height:.1f}',
                         (p.get_x() + p.get_width() / 2, height),
                         ha='center', va='bottom', fontsize=9)
axes[0, 0].set_title('不同行政区平均租金')
axes[0, 0].set_xlabel('行政区')
axes[0, 0].set_ylabel('平均租金/元')
axes[0, 0].tick_params(axis='x', rotation=45)

sns.boxplot(x='租房类型', y='租房价格/元', data=hc2,
            palette={'Whole': '#2E86AB', 'Shared': '#A23B72'}, ax=axes[0, 1])
axes[0, 1].set_title('不同租房类型租金箱线图')
axes[0, 1].set_xlabel('租房类型')
axes[0, 1].set_ylabel('租金/元')

sns.violinplot(x='是否有电梯_label', y='租房价格/元', data=hc2,
               palette=['#8FC9FF', '#FFB3C1'], ax=axes[1, 0])
mean_vals = hc2.groupby('是否有电梯_label')['租房价格/元'].mean().reset_index()
for i, val in enumerate(mean_vals['租房价格/元']):
    axes[1, 0].scatter(i, val, color='black', s=40, zorder=10)
axes[1, 0].set_title('有无电梯租金小提琴图')
axes[1, 0].set_xlabel('是否有电梯')
axes[1, 0].set_ylabel('租金/元')

for floor in ['L', 'M', 'H']:
    subset = hc2[hc2['楼层'] == floor]
    if not subset.empty:
        sns.kdeplot(data=subset, x='租房价格/元', ax=axes[1, 1],
                    fill=False, label=floor)
axes[1, 1].set_title('不同楼层位置租金密度曲线')
axes[1, 1].set_xlabel('租金/元')
axes[1, 1].set_ylabel('密度')
axes[1, 1].legend(title='楼层位置')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_14_homework_four.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表15: 原始相关性热力图（RdBu_r配色） ----------
print('  图表15: 原始相关性热力图')
house_corr = house_new.copy()

temp = pd.DataFrame(house_corr['行政区'].value_counts()).reset_index()
temp.columns = ['行政区', '行政区租屋数量/间']
house_corr = house_corr.merge(temp, how='left', on='行政区')

temp = house_corr.groupby('社区ID')['房屋面积/平方米'].mean().reset_index()
temp.columns = ['社区ID', '小区租屋平均面积/平方米']
house_corr = house_corr.merge(temp, how='left', on='社区ID')

temp = house_corr.groupby('行政区')['房屋面积/平方米'].mean().reset_index()
temp.columns = ['行政区', '行政区租屋平均面积/平方米']
house_corr = house_corr.merge(temp, how='left', on='行政区')

house_corr = house_corr.drop(columns=['线路代码', '车站代码'], errors='ignore')
numeric_cols = house_corr.select_dtypes(include=[np.number]).columns

plt.figure(figsize=(20, 10), dpi=150)
sns.heatmap(house_corr[numeric_cols].corr(), annot=True, vmax=1,
            linewidths=0.3, linecolor='grey', cmap='RdBu_r', fmt='.2g')
plt.title('数值特征相关性热力图（含聚合特征）')
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_15_correlation.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表16: 作业相关性热力图（coolwarm配色） ----------
print('  图表16: 作业相关性热力图')
agg = house_new.copy()

agg_temp = pd.DataFrame(agg['行政区'].value_counts()).reset_index()
agg_temp.columns = ['行政区', '行政区租屋数量/间']
agg = agg.merge(agg_temp, how='left', on='行政区')

agg_temp = agg.groupby('社区ID')['房屋面积/平方米'].mean().reset_index()
agg_temp.columns = ['社区ID', '小区租屋平均面积/平方米']
agg = agg.merge(agg_temp, how='left', on='社区ID')

agg_temp = agg.groupby('行政区')['房屋面积/平方米'].mean().reset_index()
agg_temp.columns = ['行政区', '行政区租屋平均面积/平方米']
agg = agg.merge(agg_temp, how='left', on='行政区')

oh_cols = ['行政区', '租房类型', '楼层', '是否有电梯']
oh = pd.get_dummies(agg[oh_cols], columns=oh_cols)

agg_full = pd.concat([agg.drop(columns=oh_cols), oh], axis=1)
agg_full = agg_full.drop(columns=['线路代码', '车站代码'], errors='ignore')

numeric_cols2 = agg_full.select_dtypes(include=[np.number]).columns
corr = agg_full[numeric_cols2].corr()

plt.figure(figsize=(18, 14), dpi=150)
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2g',
            linewidths=0.3, linecolor='grey', vmax=1, vmin=-1)
plt.title('数值特征相关性热力图（含聚合特征与独热编码）', fontsize=18)
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_16_correlation_coolwarm.png'), dpi=150, bbox_inches='tight')
plt.close()

# ---------- 图表17: 整体流程图 ----------
print('  图表17: 整体流程图')
fig, ax = plt.subplots(figsize=(18, 3.5), dpi=150)
ax.set_xlim(0, 18)
ax.set_ylim(0, 3.5)
ax.axis('off')

steps = ['数据采集', '数据预处理', '探索性分析', '特征工程', '模型构建', '结果评估', '结论与展望']
n = len(steps)
box_w = 1.8
box_h = 1.0
spacing = (18 - n * box_w) / (n + 1)
y_c = 1.75

for i, step in enumerate(steps):
    x = spacing + i * (box_w + spacing)
    fancy = FancyBboxPatch((x, y_c - box_h / 2), box_w, box_h,
                           boxstyle='round,pad=0.15',
                           facecolor='#4E79A7', edgecolor='#2C5F8A',
                           linewidth=2, zorder=2)
    ax.add_patch(fancy)
    ax.text(x + box_w / 2, y_c, step,
            ha='center', va='center', fontsize=13,
            color='white', fontweight='bold', zorder=3)
    if i < n - 1:
        x_start = x + box_w
        x_end = spacing + (i + 1) * (box_w + spacing)
        ax.annotate('', xy=(x_end, y_c), xytext=(x_start, y_c),
                    arrowprops=dict(arrowstyle='->', color='#2C5F8A', lw=2.5),
                    zorder=1)

ax.set_title('整体流程图', fontsize=18, fontweight='bold', pad=15)
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_17_flowchart.png'), dpi=150, bbox_inches='tight')
plt.close()

# ============================================================
# 完成
# ============================================================
print('\n' + '=' * 60)
print('  所有图表生成完成！')
print(f'  输出目录: {OUTPUT_DIR}')
print('  生成文件:')
for f in sorted(os.listdir(OUTPUT_DIR)):
    if f.endswith('.png'):
        print(f'    - {f}')
print('=' * 60)
