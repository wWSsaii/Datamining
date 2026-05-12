import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell4 = nb['cells'][4]
lines4 = cell4['source']

print(f'Cell 4 has {len(lines4)} lines')
for i, l in enumerate(lines4):
    if 'for bar in bars' in l and ('\\n' in l or '\n' not in l):
        print(f'PROBLEM at line {i}: contains backslash-n={chr(92) in l}, contains real n={chr(10) in l}')
        print(f'  repr: {repr(l)}')

print()
print('Now fixing...')

new_lines = []
i = 0
while i < len(lines4):
    l = lines4[i]
    if chr(92) + 'n' in l and 'for bar in bars' in l:
        print(f'Splitting line {i}')
        indent = '    '
        new_lines.append(indent + 'for bar in bars:\n')
        new_lines.append(indent + '    height = bar.get_height()\n')
        new_lines.append(indent + '    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,\n')
        new_lines.append(indent + "             f'{int(height)}', ha='center', va='bottom', fontsize=font)\n")
        i += 1
    else:
        new_lines.append(l)
        i += 1

nb['cells'][4]['source'] = new_lines

with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('Done!')

with open(nb_path, 'r', encoding='utf-8') as f:
    nb2 = json.load(f)

lines_check = nb2['cells'][4]['source']
print()
print('Verification - lines 140-147:')
for i in range(140, min(148, len(lines_check))):
    print(f'  {i}: {repr(lines_check[i][:60])}')
