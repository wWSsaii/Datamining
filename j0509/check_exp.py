import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for ci, cell in enumerate(nb['cells']):
    src = ''.join(cell['source'])
    if '实验作业' in src or 'bar_label' in src or '年龄分布分析结论' in src or '相关系数绝对值最大' in src:
        print(f'--- Cell {ci} (type={cell["cell_type"]}) ---')
        for li, line in enumerate(cell['source']):
            print(f'  {li}: {repr(line)}')
        print()
