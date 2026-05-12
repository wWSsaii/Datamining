import json

nb_path = r'd:\桌面\数据挖掘\j0509\n7_1 (1).ipynb'
with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cell = nb['cells'][4]
lines = cell['source']

print(f'Line 141: {repr(lines[141])}')
print(f'Line 142: {repr(lines[142])}')
print(f'Line 143: {repr(lines[143])}')
