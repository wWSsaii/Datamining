import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# === 修复 Cell 4 中合并成一行的问题（第142行）===
cell4 = nb['cells'][4]
lines4 = cell4['source']

for i, l in enumerate(lines4):
    if l.startswith('    for bar in bars:') and '\n' in l:
        lines4[i] = (
            '    for bar in bars:\n'
            '        height = bar.get_height()\n'
            '        plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,\n'
            "             f'{int(height)}', ha='center', va='bottom', fontsize=font)\n"
        )
        print(f'[OK] Fixed merged line at index {i}')

# === 在实验作业区域补充年龄分布分析代码 ===
# 找到实验作业 Markdown 单元格后的位置
exp_analysis_code = [
    "import pandas as pd\n",
    "import matplotlib.pyplot as plt\n",
    "\n",
    "plt.rcParams['font.sans-serif']=['SimHei']\n",
    "plt.rcParams['axes.unicode_minus'] = False\n",
    "\n",
    "data = pd.read_csv(r'D:\\第三版数据挖掘\\第3版正文数据与代码\\chapter7\\demo\\data\\数据预处理.csv', encoding='UTF-8')\n",
    "data.set_index(['客户ID'], inplace=True)\n",
    "\n",
    "# 5岁间隔年龄分布分析\n",
    "age_bins_5 = range(0, max(data['年龄']) + 6, 5)\n",
    "age_groups_5 = ['{}-{}'.format(b, b + 4) for b in age_bins_5[:-1]]\n",
    "data['年龄分组_5'] = pd.cut(data['年龄'], bins=age_bins_5, labels=age_groups_5, right=False)\n",
    "age_dist_5 = data['年龄分组_5'].value_counts().sort_index()\n",
    "\n",
    "# 10岁间隔年龄分布分析（对比）\n",
    "age_bins_10 = range(0, max(data['年龄']) + 11, 10)\n",
    "age_groups_10 = ['{}-{}'.format(b, b + 9) for b in age_bins_10[:-1]]\n",
    "data['年龄分组_10'] = pd.cut(data['年龄'], bins=age_bins_10, labels=age_groups_10, right=False)\n",
    "age_dist_10 = data['年龄分组_10'].value_counts().sort_index()\n",
    "\n",
    "# 找出人数最多和最少的年龄组\n",
    "max_group_10 = age_dist_10.idxmax()\n",
    "max_count_10 = age_dist_10.max()\n",
    "max_group_5 = age_dist_5.idxmax()\n",
    "max_count_5 = age_dist_5.max()\n",
    "min_group_5 = age_dist_5.idxmin()\n",
    "min_count_5 = age_dist_5.min()\n",
    "\n",
    "print('=== 10岁间隔 ===')\n",
    "print(f'人数最多的年龄组: {max_group_10}，共 {max_count_10} 人')\n",
    "print()\n",
    "print('=== 5岁间隔 ===')\n",
    "print(f'人数最多的年龄组: {max_group_5}，共 {max_count_5} 人')\n",
    "print(f'人数最少的年龄组: {min_group_5}，共 {min_count_5} 人')\n",
    "print()\n",
    "print('=== 分布变化分析 ===')\n",
    "print(f'人数最多的年龄组从 {max_group_10} 变为 {max_group_5}')\n",
]

exp_markdown_analysis = [
    "### 5岁间隔年龄分布分析结论\n",
    "\n",
    "- **10岁间隔**：人数最多的年龄组为 `___`，共 ___ 人\n",
    "- **5岁间隔**：人数最多的年龄组为 `___`，共 ___ 人；人数最少的年龄组为 `___`，共 ___ 人\n",
    "- **变化分析**：人数最多的年龄组从 ___ 区间变为 ___ 区间\n",
    "\n",
    "| 年龄组 | 人数 |\n",
    "|--------|------|\n",
    "| ___-___ | ___ |\n",
]

# 找到最后一个空 code 单元格的位置
insert_idx = None
for ci in range(len(nb['cells']) - 1, -1, -1):
    cell = nb['cells'][ci]
    src = ''.join(cell['source'])
    if cell['cell_type'] == 'code' and src.strip() == '':
        insert_idx = ci
        break

if insert_idx is None:
    insert_idx = len(nb['cells'])

# 替换空的 code 单元格为年龄分布分析代码
nb['cells'][insert_idx]['source'] = exp_analysis_code
print(f'[OK] Replaced empty cell at index {insert_idx} with age distribution analysis code')

# 在其后添加分析结论 Markdown
exp_markdown_cell = {
    "cell_type": "markdown",
    "metadata": {},
    "source": exp_markdown_analysis
}
nb['cells'].insert(insert_idx + 1, exp_markdown_cell)
print(f'[OK] Added analysis conclusion markdown cell after index {insert_idx}')

with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('All fixes applied successfully!')
