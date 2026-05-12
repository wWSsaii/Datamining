import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell4 = nb['cells'][4]
lines4 = cell4['source']

for i, l in enumerate(lines4):
    if i >= 140 and i <= 145:
        has_nl = '\n' in l
        print(f'Line {i}: starts_with_check={l.startswith("    for bar")}, contains_newline={has_nl}')
        print(f'  repr[0:80]: {repr(l[:80])}')
