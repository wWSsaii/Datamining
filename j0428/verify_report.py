from docx import Document

doc = Document(r'd:\桌面\数据挖掘\j0428\房屋租金影响因素分析与预测分析报告.docx')

chapters = ['第一章', '第二章', '第三章', '第四章', '第五章', '第六章']
found_chapters = set()
for p in doc.paragraphs:
    for ch in chapters:
        if ch in p.text and '章' in p.text[:6]:
            found_chapters.add(ch)

print('=== 章节检查 ===')
for ch in chapters:
    print(f'  {ch}: {"OK" if ch in found_chapters else "MISSING"}')

cover_items = ['房屋租金影响因素分析与预测分析报告', '数据挖掘', '2025年5月']
found_cover = set()
for p in doc.paragraphs[:10]:
    for item in cover_items:
        if item in p.text:
            found_cover.add(item)

print('\n=== 封面检查 ===')
for item in cover_items:
    print(f'  {item}: {"OK" if item in found_cover else "MISSING"}')

print('\n=== 表格检查 ===')
for i, table in enumerate(doc.tables):
    rows = len(table.rows)
    cols = len(table.columns)
    first_cell = table.cell(0, 0).text
    print(f'  表格{i+1}: {rows}行 x {cols}列, 首格="{first_cell}"')

print('\n=== 图片检查 ===')
img_count = 0
for rel in doc.part.rels.values():
    if 'image' in rel.reltype:
        img_count += 1
print(f'  嵌入图片总数: {img_count}')

print('\n=== 代码检查 ===')
code_keywords = ['import pandas', 'import numpy', 'def ', '.fit(', '.predict(']
code_found = False
for p in doc.paragraphs:
    for kw in code_keywords:
        if kw in p.text:
            code_found = True
            print(f'  发现代码: {p.text[:80]}')
            break
if not code_found:
    print('  无代码内容: OK')

print('\n=== 图标题检查 ===')
fig_count = 0
for p in doc.paragraphs:
    if p.text.startswith('图') and '-' in p.text[:5]:
        fig_count += 1
print(f'  图标题总数: {fig_count}')
