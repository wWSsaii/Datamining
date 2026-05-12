import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell4 = nb['cells'][4]
lines4 = cell4['source']

for i, l in enumerate(lines4):
    if l.startswith('    for bar in bars:'):
        print(f'Line {i}: height={("height" in l)}, plt.text={("plt.text" in l)}')
        print(f'  repr: {repr(l)}')
