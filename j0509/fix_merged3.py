import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell4 = nb['cells'][4]
lines4 = cell4['source']

new_lines = []
i = 0
fixed_count = 0
while i < len(lines4):
    l = lines4[i]
    if l.startswith('    for bar in bars:') and '\n' in l:
        print(f'Splitting line {i}: {repr(l[:60])}')
        indent = '    '
        new_lines.append(indent + 'for bar in bars:\n')
        new_lines.append(indent + '    height = bar.get_height()\n')
        new_lines.append(indent + '    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,\n')
        new_lines.append(indent + "             f'{int(height)}', ha='center', va='bottom', fontsize=font)\n")
        fixed_count += 1
        i += 1
    else:
        new_lines.append(l)
        i += 1

if fixed_count > 0:
    nb['cells'][4]['source'] = new_lines
    print(f'Fixed {fixed_count} merged lines')

with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('Done!')

with open(nb_path, 'r', encoding='utf-8') as f:
    nb2 = json.load(f)

lines_check = nb2['cells'][4]['source']
print()
print(f'Cell 4 now has {len(lines_check)} lines')
print('Lines 140-148:')
for i in range(140, min(149, len(lines_check))):
    print(f'  {i}: {repr(lines_check[i][:70])}')
