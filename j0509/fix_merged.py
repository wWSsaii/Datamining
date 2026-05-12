import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell4 = nb['cells'][4]
lines4 = cell4['source']

fixed = False
for i, l in enumerate(lines4):
    if l.startswith('    for bar in bars:'):
        print(f'Found at line {i}: {repr(l)}')
        lines4[i] = (
            '    for bar in bars:\n'
            '        height = bar.get_height()\n'
            '        plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,\n'
            "             f'{int(height)}', ha='center', va='bottom', fontsize=font)\n"
        )
        print(f'Fixed to: {repr(lines4[i])}')
        fixed = True

if not fixed:
    print('No merged line found - already fixed or different format')

with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('Done')
