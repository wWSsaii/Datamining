import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell4 = nb['cells'][4]
lines4 = cell4['source']

print(f'Current line count: {len(lines4)}')
for i in range(138, min(160, len(lines4))):
    print(f'  {i}: {repr(lines4[i][:70])}')

new_lines = []
skip_mode = False
i = 0
while i < len(lines4):
    l = lines4[i]
    if l.startswith('    for bar in bars:') and i + 1 < len(lines4):
        nl = lines4[i+1]
        if nl.startswith('        height = bar.get_height()'):
            new_lines.append('    for bar in bars:\n')
            new_lines.append('        height = bar.get_height()\n')
            new_lines.append('        plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,\n')
            new_lines.append("             f'{int(height)}', ha='center', va='bottom', fontsize=font)\n")
            i += 2
            while i < len(lines4) and lines4[i].startswith('        height = bar.get_height()'):
                i += 1
            print(f'Fixed merged block, skipped duplicate lines, now at i={i}')
        else:
            new_lines.append(l)
            i += 1
    else:
        new_lines.append(l)
        i += 1

print(f'New line count: {len(new_lines)}')
for i in range(138, min(155, len(new_lines))):
    print(f'  {i}: {repr(new_lines[i][:70])}')

nb['cells'][4]['source'] = new_lines
with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('Done!')
