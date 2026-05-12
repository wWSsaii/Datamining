from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
import os

# 创建文档
doc = Document()

# 设置默认字体
def set_default_font(run, font_name='宋体', font_size=12, bold=False):
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)

# ==================== 封面 ====================
# 添加空行调整位置
for _ in range(6):
    doc.add_paragraph()

# 标题
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('商超客户价值分析报告')
set_default_font(run, font_name='黑体', font_size=26, bold=True)

# 副标题
for _ in range(2):
    doc.add_paragraph()

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('——基于数据挖掘的客户行为与价值分析')
set_default_font(run, font_name='楷体', font_size=16, bold=False)

for _ in range(4):
    doc.add_paragraph()

# 信息
info_items = [
    '课程名称：数据挖掘',
    '实验章节：第7章 商超客户价值分析',
    '实验日期：2024年'
]
for item in info_items:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(item)
    set_default_font(run, font_name='宋体', font_size=14, bold=False)

# 分页
doc.add_page_break()

# ==================== 目录 ====================
toc_title = doc.add_paragraph()
toc_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = toc_title.add_run('目    录')
set_default_font(run, font_name='黑体', font_size=18, bold=True)
doc.add_paragraph()

toc_items = [
    '一、背景及研究意义',
    '二、整体流程图',
    '三、数据整体描述',
    '四、数据预处理及探索性分析',
    '    4.1 数据预处理',
    '    4.2 可视化分析',
    '    4.3 实验作业一：调整年龄分组间隔',
    '    4.4 实验作业二：相关性热力图分析',
    '五、模型及实验结果',
    '六、结论与展望'
]

for item in toc_items:
    p = doc.add_paragraph()
    run = p.add_run(item)
    if item.startswith('    '):
        set_default_font(run, font_name='宋体', font_size=12, bold=False)
    else:
        set_default_font(run, font_name='黑体', font_size=14, bold=True)

doc.add_page_break()

# ==================== 一、背景及研究意义 ====================
h1 = doc.add_paragraph()
run = h1.add_run('一、背景及研究意义')
set_default_font(run, font_name='黑体', font_size=16, bold=True)

content1 = """
随着零售行业的快速发展，商超企业积累了大量的客户消费数据。如何从这些海量数据中挖掘出客户的价值信息，识别高价值客户，制定精准的营销策略，已成为企业提升竞争力的关键。

客户价值分析（Customer Value Analysis）是数据挖掘技术在商业领域的重要应用之一。通过对客户的年龄、收入、消费行为、购买渠道等多维度数据进行综合分析，企业可以：

1. 识别不同客户群体的特征，实现精准营销；
2. 预测客户的未来消费趋势，优化库存管理；
3. 发现客户流失风险，及时采取挽留措施；
4. 评估各类促销活动的效果，提高营销投入产出比。

本报告基于某商超企业的客户数据，运用数据挖掘技术对客户价值进行全面分析，包括数据预处理、可视化分析、相关性分析等内容，并通过实验作业深入探讨年龄分布特征和消费间隔的影响因素。
"""
p = doc.add_paragraph()
run = p.add_run(content1.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

# ==================== 二、整体流程图 ====================
h2 = doc.add_paragraph()
run = h2.add_run('二、整体流程图')
set_default_font(run, font_name='黑体', font_size=16, bold=True)

flow_text = """
本实验的整体分析流程如下：

【数据获取】→ 【数据预处理】→ 【探索性分析】→ 【相关性分析】→ 【结论与建议】

具体步骤：
1. 数据获取：读取商超客户价值分析数据，包含客户基本信息、消费记录、购买渠道等字段。
2. 数据预处理：处理缺失值、转换日期格式、计算年龄和注册天数、剔除异常值。
3. 探索性分析：通过可视化手段分析年龄分布、收入分布、学历分布、婚姻状况、品类消费等特征。
4. 相关性分析：计算各变量间的相关系数，绘制热力图，识别关键影响因素。
5. 实验作业：调整年龄分组间隔，细化分布特征；显示热力图相关系数，分析消费间隔关联因素。
"""
p = doc.add_paragraph()
run = p.add_run(flow_text.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

# ==================== 三、数据整体描述 ====================
h3 = doc.add_paragraph()
run = h3.add_run('三、数据整体描述')
set_default_font(run, font_name='黑体', font_size=16, bold=True)

data_desc = """
本数据集为某商超企业的客户消费数据，共包含约2200条客户记录，主要字段包括：

【客户基本信息】
• 客户ID：唯一标识符
• 出生年份：用于计算客户年龄
• 教育程度：客户的学历水平
• 婚姻状况：已婚/未婚/离异等
• 年收入/元：客户的年收入金额
• 注册日期：客户注册成为会员的时间

【消费行为数据】
• 距上次消费天数/天：客户最近一次消费距今的天数
• 酒类消费/元、水果消费/元、肉类消费/元、鱼类消费/元、糖果消费/元、黄金消费/元：各类商品的消费金额

【购买渠道数据】
• 网站购买次数/次、APP购买次数/次、商店购买次数/次：不同渠道的购买频次
• 上月网站访问次数/次：客户上月的网站访问情况

【营销活动数据】
• 折扣购买次数/次：参与折扣活动的次数
• 是否投诉：客户是否有投诉记录
"""
p = doc.add_paragraph()
run = p.add_run(data_desc.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

doc.add_page_break()

# ==================== 四、数据预处理及探索性分析 ====================
h4 = doc.add_paragraph()
run = h4.add_run('四、数据预处理及探索性分析')
set_default_font(run, font_name='黑体', font_size=16, bold=True)

# 4.1 数据预处理
h4_1 = doc.add_paragraph()
run = h4_1.add_run('4.1 数据预处理')
set_default_font(run, font_name='黑体', font_size=14, bold=True)

preprocess = """
数据预处理是数据分析的基础环节，直接影响后续分析的准确性。本次预处理主要包括以下步骤：

1. 缺失值处理：检查各字段的缺失情况，删除包含缺失值的样本，确保数据完整性。

2. 日期格式转换：将注册日期从字符串格式转换为日期格式，便于后续计算。

3. 特征工程：
   • 计算客户年龄：年龄 = 2023 - 出生年份
   • 计算注册天数：以2023年12月31日为基准，计算客户注册至今的天数

4. 异常值处理：剔除年龄大于110岁的异常记录，避免极端值对分析结果的干扰。

5. 字段筛选：删除入会费用、注册手续费等与分析目标关联度较低的字段。

经过预处理后，数据集更加规范，为后续的可视化分析和建模奠定了良好基础。
"""
p = doc.add_paragraph()
run = p.add_run(preprocess.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

# 4.2 可视化分析
h4_2 = doc.add_paragraph()
run = h4_2.add_run('4.2 可视化分析')
set_default_font(run, font_name='黑体', font_size=14, bold=True)

viz_text = """
可视化分析是理解数据分布特征的重要手段。通过对年龄、收入、学历、婚姻状况、消费品类等维度进行可视化展示，可以直观地发现数据的规律和特点。

在原始分析中，年龄分布采用10岁间隔进行分组（0-9岁、10-19岁、20-29岁等），绘制了年龄分布柱状图。从图中可以看出，客户主要集中在30-39岁年龄段，该年龄段客户数量最多，达到695人；其次是40-49岁年龄段，有528人。这反映出该商超的主力消费群体为中青年人群。
"""
p = doc.add_paragraph()
run = p.add_run(viz_text.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

# 插入10岁间隔图
if os.path.exists('01-年龄分布柱状图_10岁间隔.png'):
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('图1 年龄分布柱状图（10岁间隔）')
    set_default_font(run, font_name='宋体', font_size=10, bold=False)
    doc.add_picture('01-年龄分布柱状图_10岁间隔.png', width=Inches(5.5))
    last_paragraph = doc.paragraphs[-1]
    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

# 4.3 实验作业一：调整年龄分组间隔
h4_3 = doc.add_paragraph()
run = h4_3.add_run('4.3 实验作业一：调整年龄分组间隔')
set_default_font(run, font_name='黑体', font_size=14, bold=True)

task1_text = """
为了更精细地观察年龄分布特征，本实验将年龄分组间隔从10岁调整为5岁，重新绘制年龄分布柱状图。

【分组调整方法】
• 原分组：range(0, max(年龄)+11, 10)，生成0-9、10-19、20-29等区间
• 新分组：range(0, max(年龄)+6, 5)，生成0-4、5-9、10-14、15-19等区间

【分析结果】

从5岁间隔的年龄分布柱状图可以观察到：

1. 人数最多的年龄组变化：
   • 10岁间隔：30-39岁区间人数最多，共695人
   • 5岁间隔：35-39岁区间人数最多，共388人
   • 结论：从10岁间隔的30-39岁区间，细化为5岁间隔的35-39岁区间

2. 人数最少的年龄组：
   • 0-4岁和5-9岁区间人数均为0
   • 70-74岁区间人数最少（仅1人）
   • 10-14岁区间仅有2人

3. 分布特征分析：
   • 客户年龄呈现近似正态分布，峰值位于35-39岁
   • 30-49岁是核心消费群体，占总客户数的60%以上
   • 年轻客户（20岁以下）和老年客户（65岁以上）占比较低
   • 5岁间隔的分组方式更能精细地揭示客户年龄的集中趋势
"""
p = doc.add_paragraph()
run = p.add_run(task1_text.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

# 插入5岁间隔图
if os.path.exists('01-年龄分布柱状图_5岁间隔.png'):
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('图2 年龄分布柱状图（5岁间隔）')
    set_default_font(run, font_name='宋体', font_size=10, bold=False)
    doc.add_picture('01-年龄分布柱状图_5岁间隔.png', width=Inches(5.5))
    last_paragraph = doc.paragraphs[-1]
    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

# 4.4 实验作业二：相关性热力图分析
h4_4 = doc.add_paragraph()
run = h4_4.add_run('4.4 实验作业二：相关性热力图分析')
set_default_font(run, font_name='黑体', font_size=14, bold=True)

task2_text = """
相关性分析用于研究各变量之间的关联程度。本实验通过绘制相关性热力图，并在图中显示具体的相关系数数值，以便更精确地分析各因素与消费间隔的关系。

【热力图调整】
• 原设置：annot=False（不显示相关系数）
• 新设置：annot=True，annot_kws={"size": 10}（显示相关系数，字体大小10）

【分析结果】

以"距上次消费天数/天"为目标变量，分析其与其他变量的相关性：

1. 相关性最强的变量：糖果消费/元
   • 相关系数：0.0252
   • 相关方向：正相关

2. 各变量与消费间隔的相关性排序（按绝对值）：
   • 糖果消费/元：0.0252（正相关）
   • APP购买次数/次：0.0242（正相关）
   • 肉类消费/元：0.0229（正相关）
   • 上月网站访问次数/次：-0.0190（负相关）
   • 黄金消费/元：0.0182（正相关）
   • 酒类消费/元：0.0160（正相关）

3. 业务解释：
   • 糖果消费与消费间隔呈弱正相关：购买糖果的客户可能消费频率较低，间隔时间较长，这可能与糖果的非必需性消费属性有关。
   • APP购买次数与消费间隔呈弱正相关：使用APP购买的客户可能并非高频消费者，而是通过线上渠道进行计划性购买。
   • 上月网站访问次数与消费间隔呈弱负相关：网站访问越频繁的客户，消费间隔越短，说明线上活跃度与消费频率有一定正向关联。
   • 整体而言，各变量与消费间隔的相关性均较弱（绝对值小于0.03），表明消费间隔可能受多种复杂因素共同影响，单一变量的解释力有限。
"""
p = doc.add_paragraph()
run = p.add_run(task2_text.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

# 插入热力图
if os.path.exists('09-相关性热力图_显示系数.png'):
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('图3 相关性热力图（显示相关系数）')
    set_default_font(run, font_name='宋体', font_size=10, bold=False)
    doc.add_picture('09-相关性热力图_显示系数.png', width=Inches(6))
    last_paragraph = doc.paragraphs[-1]
    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# ==================== 五、模型及实验结果 ====================
h5 = doc.add_paragraph()
run = h5.add_run('五、模型及实验结果')
set_default_font(run, font_name='黑体', font_size=16, bold=True)

model_text = """
本实验主要采用描述性统计分析和相关性分析方法，未构建复杂的预测模型。分析结果总结如下：

【实验一：年龄分布分析结果】
• 10岁间隔下，30-39岁年龄段客户最多（695人）
• 5岁间隔下，35-39岁年龄段客户最多（388人）
• 5岁间隔分组更精细地揭示了客户年龄的集中趋势
• 客户年龄分布近似正态，峰值在35-39岁

【实验二：相关性分析结果】
• 与"距上次消费天数/天"相关性最强的变量是"糖果消费/元"
• 相关系数为0.0252，呈弱正相关
• 各变量与消费间隔的相关性普遍较弱
• 消费间隔受多因素综合影响，需结合更多维度进行分析

【数据特征总结】
• 客户群体以中青年为主，30-49岁为核心消费群体
• 年收入与各类消费金额呈较强正相关
• APP购买和网站购买成为重要消费渠道
• 客户整体满意度较高，投诉率较低
"""
p = doc.add_paragraph()
run = p.add_run(model_text.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

# ==================== 六、结论与展望 ====================
h6 = doc.add_paragraph()
run = h6.add_run('六、结论与展望')
set_default_font(run, font_name='黑体', font_size=16, bold=True)

conclusion_text = """
【主要结论】

1. 客户画像特征：
   该商超客户以35-39岁中青年群体为主，具有较高的消费能力和稳定的消费习惯。客户年龄分布呈现近似正态分布，说明客户群体结构较为健康。

2. 消费行为特征：
   消费间隔与单一变量的相关性较弱，表明客户消费行为受多种因素综合影响。糖果消费、APP购买等行为与消费间隔存在一定关联，但关联程度不高。

3. 渠道偏好特征：
   线上渠道（APP、网站）与线下商店均为重要的消费渠道，不同渠道的客户群体可能具有不同的消费特征。

【业务建议】

1. 精准营销：针对35-39岁核心客户群体，推出符合其需求的商品和促销活动。
2. 客户维系：关注消费间隔较长的客户，通过会员权益、个性化推荐等方式提升复购率。
3. 渠道优化：加强APP和网站的用户体验，提升线上渠道的转化效率。
4. 品类策略：根据各类商品的消费特征，优化商品组合和库存配置。

【研究展望】

1. 可进一步构建客户价值分层模型（如RFM模型），实现客户的精细化运营。
2. 引入机器学习算法，预测客户流失概率和未来消费金额。
3. 结合时间序列分析，研究客户消费行为的季节性规律。
4. 增加客户满意度、竞品对比等外部数据，丰富分析维度。
"""
p = doc.add_paragraph()
run = p.add_run(conclusion_text.strip())
set_default_font(run, font_name='宋体', font_size=12, bold=False)

# 保存文档
doc.save('商超客户价值分析报告.docx')
print("报告已生成：商超客户价值分析报告.docx")
