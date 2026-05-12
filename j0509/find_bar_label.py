import json, sys, os

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
fix_py = r'd:\桌面\数据挖掘\j0509\fix_nb.py'

with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

print(f'Total cells: {len(nb["cells"])}')

found = False
for ci, cell in enumerate(nb['cells']):
    for li, line in enumerate(cell['source']):
        if 'bar_label' in line:
            print(f'Cell {ci}, line {li}: {repr(line)}')
            found = True

if not found:
    print('bar_label NOT found anywhere!')

sys.stdout.flush()
