import json

with open(r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell = nb['cells'][5]
lines = cell['source']

for i, l in enumerate(lines):
    if 'bar_label' in l:
        print(f'Found bar_label at line {i}: {repr(l)}')
        indent = '    '
        lines[i] = indent + 'for bar in bars:\n' + indent + '    height = bar.get_height()\n' + indent + "    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,\n" + indent + "             f'{int(height)}', ha='center', va='bottom', fontsize=font)\n"
        print(f'Replaced with: {repr(lines[i])}')

with open(r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('Done!')
