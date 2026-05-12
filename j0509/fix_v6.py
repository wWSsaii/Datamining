import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell4 = nb['cells'][4]
lines4 = cell4['source']

print(f'Total lines: {len(lines4)}')

new_lines = []
i = 0
while i < len(lines4):
    l = lines4[i]
    if l.startswith('    for bar in bars:') and '\n' in l:
        if 'height' in l and 'plt.text' in l:
            indent = '    '
            new_lines.append(indent + 'for bar in bars:\n')
            new_lines.append(indent + '    height = bar.get_height()\n')
            new_lines.append(indent + '    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,\n')
            new_lines.append(indent + "             f'{int(height)}', ha='center', va='bottom', fontsize=font)\n")
            i += 1
        else:
            new_lines.append(l)
            i += 1
    else:
        new_lines.append(l)
        i += 1

print(f'Old: {len(lines4)}, New: {len(new_lines)}')

nb['cells'][4]['source'] = new_lines
with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('Written!')

with open(nb_path, 'r', encoding='utf-8') as f:
    nb2 = json.load(f)

lc = nb2['cells'][4]['source']
print(f'Cell 4 has {len(lc)} lines')
for i in range(138, min(155, len(lc))):
    print(f'  {i}: {repr(lc[i][:70])}')
