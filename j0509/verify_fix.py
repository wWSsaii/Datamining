import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell = nb['cells'][4]
lines = cell['source']
for i, l in enumerate(lines):
    if 'bar_label' in l:
        print(f'Line {i}: {repr(l)}')

for ci, cell in enumerate(nb['cells']):
    for li, line in enumerate(cell['source']):
        if 'bar_label' in line and not line.strip().startswith('#'):
            print(f'UNCOMMENTED bar_label at Cell {ci}, line {li}')
