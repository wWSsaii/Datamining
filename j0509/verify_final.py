import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

print(f'Total cells: {len(nb["cells"])}')
print()

# Check merged line
cell4 = nb['cells'][4]
lines4 = cell4['source']
print('=== Cell 4, lines 140-145 ===')
for i in range(140, 146):
    print(f'  {i}: {repr(lines4[i][:60])}')

print()

# Check exp cells
for ci, cell in enumerate(nb['cells']):
    src = ''.join(cell['source'])
    if '实验作业' in src or '年龄分布分析结论' in src or '距上次消费天数' in src or 'bar_label' not in ''.join(cell['source']) and ci >= 10:
        if cell['cell_type'] == 'code' and len(cell['source']) > 5:
            print(f'=== Cell {ci} (code, {len(cell["source"])} lines) ===')
            for li, line in enumerate(cell['source'][:5]):
                print(f'  {li}: {repr(line[:80])}')
            print('  ...')
        elif cell['cell_type'] == 'markdown':
            print(f'=== Cell {ci} (markdown) ===')
            for line in cell['source']:
                print(f'  {repr(line[:80])}')
