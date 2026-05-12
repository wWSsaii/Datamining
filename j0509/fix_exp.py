import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell4 = nb['cells'][4]
lines4 = cell4['source']

for i, l in enumerate(lines4):
    if l.startswith('    for bar in bars:') and '\\n' in l:
        lines4[i] = (
            '    for bar in bars:\n'
            '        height = bar.get_height()\n'
            '        plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,\n'
            "             f'{int(height)}', ha='center', va='bottom', fontsize=font)\n"
        )
        print(f'Fixed merged line at index {i}')

exp_cells = []
for ci, cell in enumerate(nb['cells']):
    if '实验作业' in ''.join(cell['source']):
        print(f'Found 实验作业 at cell {ci}')
        exp_cells.append(ci)

print(f'Last cell index: {len(nb["cells"]) - 1}')

for ci in exp_cells:
    print(f'Cell {ci} has {len(nb["cells"][ci]["source"])} lines')

print('Done.')
