# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

IMG_DIR = r"d:\桌面\数据挖掘\j0428\report_images"
OUTPUT_PATH = r"d:\桌面\数据挖掘\j0428\房屋租金影响因素分析与预测分析报告.docx"


def set_cell_shading(cell, color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def add_image_with_caption(doc, img_name, caption, width=Inches(6.0)):
    img_path = os.path.join(IMG_DIR, img_name)
    if os.path.exists(img_path):
        doc.add_picture(img_path, width=width)
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        p = doc.add_paragraph(f"[图片缺失: {img_name}]")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap_p = doc.add_paragraph()
    cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = cap_p.add_run(caption)
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run.font.size = Pt(10.5)
    doc.add_paragraph()


def set_paragraph_spacing(paragraph, before=0, after=0, line_spacing=1.5):
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line_spacing


def add_body_text(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run.font.size = Pt(12)
    set_paragraph_spacing(p, before=3, after=3, line_spacing=1.5)
    p.paragraph_format.first_line_indent = Cm(0.74)
    return p


def add_heading1(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = "黑体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(16)
    run.font.bold = True
    set_paragraph_spacing(p, before=12, after=6, line_spacing=1.5)
    return p


def add_heading2(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "黑体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(14)
    run.font.bold = True
    set_paragraph_spacing(p, before=6, after=3, line_spacing=1.5)
    return p


def add_heading3(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "黑体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(12)
    run.font.bold = True
    set_paragraph_spacing(p, before=3, after=3, line_spacing=1.5)
    return p


def setup_page(doc):
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)


def create_cover(doc):
    for _ in range(6):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("房屋租金影响因素分析与预测分析报告")
    run.font.name = "黑体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(36)
    run.font.bold = True
    set_paragraph_spacing(p, before=0, after=12, line_spacing=1.5)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("基于数据挖掘方法的城市住房租金分析")
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run.font.size = Pt(15)
    set_paragraph_spacing(p, before=6, after=24, line_spacing=1.5)

    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("数据挖掘")
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run.font.size = Pt(16)
    set_paragraph_spacing(p, before=6, after=6, line_spacing=1.5)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("2025年5月")
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run.font.size = Pt(16)
    set_paragraph_spacing(p, before=6, after=6, line_spacing=1.5)

    doc.add_page_break()


def create_toc(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("目 录")
    run.font.name = "黑体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(16)
    run.font.bold = True
    set_paragraph_spacing(p, before=12, after=12, line_spacing=1.5)

    toc_items = [
        ("第一章 背景及研究意义", 1),
        ("1.1 研究背景", 2),
        ("1.2 研究意义", 2),
        ("1.3 研究方法", 2),
        ("第二章 整体流程图", 1),
        ("第三章 数据整体描述", 1),
        ("3.1 数据来源", 2),
        ("3.2 数据字段说明", 2),
        ("3.3 数据基本统计", 2),
        ("第四章 数据预处理及探索性分析", 1),
        ("4.1 重复值处理", 2),
        ("4.2 缺失值处理", 2),
        ("4.3 异常值检测与处理", 2),
        ("4.4 数据变换", 2),
        ("4.5 探索性可视化分析", 2),
        ("4.6 作业新增可视化分析", 2),
        ("第五章 模型及实验结果", 1),
        ("5.1 特征工程", 2),
        ("5.2 数据变换", 2),
        ("5.3 模型训练与评估", 2),
        ("5.4 模型结果分析", 2),
        ("第六章 结论与展望", 1),
        ("6.1 主要结论", 2),
        ("6.2 模型评价", 2),
        ("6.3 研究局限性", 2),
        ("6.4 未来展望", 2),
    ]

    for title, level in toc_items:
        p = doc.add_paragraph()
        indent = "    " if level == 2 else ""
        run = p.add_run(f"{indent}{title}")
        run.font.name = "宋体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
        run.font.size = Pt(12)
        set_paragraph_spacing(p, before=2, after=2, line_spacing=1.5)

    doc.add_page_break()


def chapter1(doc):
    add_heading1(doc, "第一章 背景及研究意义")

    add_heading2(doc, "1.1 研究背景")
    add_body_text(doc, "随着城市化进程加速，城市住房租赁市场日益活跃，租金水平直接影响居民生活质量和城市人才吸引力。大量人口涌入城市，住房需求持续增长，租赁市场成为解决居住问题的重要途径。")
    add_body_text(doc, "城市住房租金受多种因素影响，包括地理位置、交通便利度、房屋面积、楼层、配套设施等。这些因素之间往往存在复杂的交互关系，使得租金定价成为一个多因素综合作用的结果。")
    add_body_text(doc, "传统租金评估依赖人工经验，缺乏科学性和客观性。房东和中介往往根据主观判断定价，租客也难以判断租金是否合理，导致市场信息不对称问题突出。")
    add_body_text(doc, "大数据和数据挖掘技术为租金分析和预测提供了新的方法论。通过对大量历史租赁数据的分析，可以发现影响租金的关键因素，建立科学的预测模型，为市场各方提供客观的参考依据。")

    add_heading2(doc, "1.2 研究意义")
    add_heading3(doc, "1.2.1 理论意义")
    add_body_text(doc, "探索数据挖掘方法在住房租金领域的应用，丰富城市住房研究的量化分析框架。将机器学习技术引入租金分析，有助于推动住房经济学与数据科学的交叉融合。")
    add_heading3(doc, "1.2.2 实践意义")
    add_body_text(doc, "为租客提供租金参考，帮助其判断租金合理性；为房东提供定价依据，避免定价过高或过低；为政府制定住房政策提供数据支撑，促进租赁市场健康发展。")
    add_heading3(doc, "1.2.3 技术意义")
    add_body_text(doc, "验证机器学习模型（如SVR）在租金预测中的有效性，评估不同模型的预测性能，为后续研究提供技术参考和模型选择依据。")

    add_heading2(doc, "1.3 研究方法")
    add_body_text(doc, "本研究采用描述性统计、探索性数据分析（EDA）等方法揭示租金影响因素，通过多维度可视化分析各因素与租金的关系。")
    add_body_text(doc, "使用支持向量回归（SVR）等机器学习模型进行租金预测，包括LinearSVR和SVR(kernel='rbf')两种模型，并通过MSE、MAE、R²等指标评估模型性能。")
    add_body_text(doc, "通过多维度可视化呈现分析结果，包括箱线图、散点图、热力图等多种图表形式，直观展示各因素与租金的关系及模型预测效果。")


def chapter2(doc):
    doc.add_page_break()
    add_heading1(doc, "第二章 整体流程图")
    add_image_with_caption(doc, "fig_17_flowchart.png", "图2-1 房屋租金影响因素分析与预测整体流程图")
    add_body_text(doc, "本研究整体流程包括七个阶段：（1）数据采集：收集房屋租赁数据和地铁站位置数据；（2）数据预处理：包括重复值处理、缺失值处理、异常值检测与处理、数据变换等；（3）探索性分析：通过多维度可视化分析各因素与租金的关系；（4）特征工程：构造聚合特征、独热编码、标准化等；（5）模型构建：使用LinearSVR和SVR(kernel='rbf')进行训练；（6）结果评估：使用MSE、MAE、R²等指标评估模型性能；（7）结论与展望：总结研究发现并提出改进方向。")


def chapter3(doc):
    doc.add_page_break()
    add_heading1(doc, "第三章 数据整体描述")

    add_heading2(doc, "3.1 数据来源")
    add_body_text(doc, "房屋租赁数据（houses.csv）：来源于某市房屋租赁平台，包含11128条记录、10个字段，涵盖行政区、租房类型、房屋面积、租金价格、楼层、电梯情况、社区信息及地理位置等信息。")
    add_body_text(doc, "地铁站位置数据（metro.csv）：来源于公开交通数据，包含274条记录、3个字段，用于计算房屋与最近地铁站的距离。")

    add_heading2(doc, "3.2 数据字段说明")
    field_data = [
        ["字段名称", "数据类型", "说明"],
        ["行政区", "字符型", "房屋所在行政区（11个城区）"],
        ["租房类型", "字符型", "整租(Whole)/合租(Shared)"],
        ["房屋面积/平方米", "整数型", "房屋建筑面积"],
        ["租房价格/元", "整数型", "月租金"],
        ["每平方米租金价格/（元/平方米）", "整数型", "单位面积租金"],
        ["楼层", "字符型", "楼层位置(L/M/H)"],
        ["最高楼层数", "浮点型", "建筑物总楼层数"],
        ["是否有电梯", "浮点型", "1=有电梯，0=无电梯"],
        ["社区ID", "整数型", "社区唯一标识"],
        ["地理位置", "字符型", "度分秒格式经纬度"],
    ]
    table = doc.add_table(rows=len(field_data), cols=3, style="Table Grid")
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row_data in enumerate(field_data):
        for j, cell_text in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = ""
            p = cell.paragraphs[0]
            run = p.add_run(cell_text)
            run.font.name = "宋体"
            run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
            run.font.size = Pt(10.5)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if i == 0:
                run.font.bold = True
                set_cell_shading(cell, "D9E2F3")
    doc.add_paragraph()

    add_heading2(doc, "3.3 数据基本统计")
    add_body_text(doc, "原始数据量：11128条记录。")
    add_body_text(doc, "重复记录：406条。")
    add_body_text(doc, "分类变量：行政区11个、租房类型2种、楼层48种（含数值型需转换）、社区ID 2964个。")
    add_body_text(doc, "数值型变量统计描述：房屋面积均值约74平方米，租金均值约3276元，每平方米租金均值约47元。")


def chapter4(doc):
    doc.add_page_break()
    add_heading1(doc, "第四章 数据预处理及探索性分析")

    add_heading2(doc, "4.1 重复值处理")
    add_body_text(doc, "检测到406条重复记录，予以剔除。剔除后剩余10722条记录。重复记录的存在可能源于数据采集过程中的重复提交或系统缓存问题，剔除重复值是保证数据质量的基础步骤。")

    add_heading2(doc, "4.2 缺失值处理")
    add_body_text(doc, "楼层字段：3条缺失（已通过异常值处理步骤间接处理）。")
    add_body_text(doc, "最高楼层数：1条缺失（已剔除）。")
    add_body_text(doc, "是否有电梯：4条缺失（剔除处理）。")
    add_body_text(doc, "最终缺失值处理方式：直接删除含缺失值的记录。由于缺失值数量较少，删除对整体数据量影响不大，且避免了填充可能引入的偏差。")

    add_heading2(doc, "4.3 异常值检测与处理")

    add_heading3(doc, "4.3.1 最高楼层数异常值")
    add_body_text(doc, "发现最高楼层数为0的异常记录，予以剔除。最高楼层数为0显然不符合实际情况，属于数据录入错误。同时剔除最高楼层数为空的记录。")

    add_heading3(doc, "4.3.2 楼层类别异常处理")
    add_body_text(doc, "部分楼层数据为数值型（如1、2、3等），需转换为分类变量。转换规则：以最高楼层数的1/3和2/3为分界点，将楼层划分为低层(L)、中层(M)、高层(H)。具体而言，楼层位置在总楼层数1/3以下的为低层(L)，1/3至2/3之间的为中层(M)，2/3以上的为高层(H)。")

    add_heading3(doc, "4.3.3 房屋面积异常值")
    add_body_text(doc, "删除面积小于5平方米的异常数据。面积过小的记录可能为车库、储物间等非住宅用途，不符合本研究的分析对象。")
    add_body_text(doc, "使用3σ原则剔除租金过高、面积过大的豪华房屋数据，避免极端值对分析结果的干扰。")

    add_heading3(doc, "4.3.4 3σ原则异常值处理")
    add_body_text(doc, "依次对租房价格、房屋面积、每平方米租金价格、最高楼层数使用3σ原则剔除异常值。3σ原则认为超出均值±3倍标准差范围的数据为异常值。处理后数据量约10349条。")

    add_heading3(doc, "4.3.5 作业新增异常值处理规则")
    add_body_text(doc, '删除\u201c每平方米租金价格\u201d大于200或小于10的异常记录。每平方米租金过高或过低均不符合市场实际情况。')
    add_body_text(doc, '删除\u201c租房价格/元\u201d与\u201c房屋面积/平方米\u201d的比值（单价）高于150或低于15的记录，进一步过滤不合理的租金数据。')
    add_body_text(doc, "清洗后保存为house_cleaned2.csv，样本数10239条。")

    add_image_with_caption(doc, "fig_01_boxplot_before.png", "图4-1 数据预处理前数值型变量箱线图")
    add_image_with_caption(doc, "fig_02_boxplot_after.png", "图4-2 数据预处理后数值型变量箱线图")

    add_heading2(doc, "4.4 数据变换")

    add_heading3(doc, "4.4.1 地理位置数据变换")
    add_body_text(doc, "将度分秒格式的经纬度转换为十进制度格式，便于后续距离计算。转换公式为：十进制度 = 度 + 分/60 + 秒/3600。")
    add_body_text(doc, "使用haversine公式计算每个房屋到最近地铁站的距离。haversine公式考虑了地球曲率，能够较准确地计算两点之间的球面距离。")

    add_heading3(doc, "4.4.2 变量名称修改")
    add_body_text(doc, '将\u201c是否有电梯\u201d字段值从1.0/0.0转换为\u201c有电梯\u201d/\u201c无电梯\u201d，使数据含义更加直观，便于后续分析和可视化展示。')

    add_heading2(doc, "4.5 探索性可视化分析")

    add_heading3(doc, "4.5.1 租金分布分析")
    add_body_text(doc, "整体租金呈右偏分布，大部分房屋租金集中在1000-5000元区间。少数高租金房屋拉长了分布的右尾。")
    add_body_text(doc, "整租房屋租金分布范围更广，中位数高于合租。整租房屋面积通常较大，因此租金水平整体偏高。")
    add_body_text(doc, "合租房屋租金集中在较低区间，分布相对集中，说明合租市场的租金差异较小。")
    add_image_with_caption(doc, "fig_03_rent_distribution.png", "图4-3 某市住房租金分布情况")

    add_heading3(doc, "4.5.2 行政区与租金关系")
    add_body_text(doc, "不同行政区的房屋数量和租金水平差异显著。城区B平均租金最高（约4868.9元），城区J平均租金最低（约1815.5元）。")
    add_body_text(doc, "经济发达区域租金明显高于外围区域，这与其地理位置、商业配套、交通便利度等因素密切相关。")
    add_image_with_caption(doc, "fig_04_district.png", "图4-4 不同行政区住房数量及租金分布")

    add_heading3(doc, "4.5.3 地铁距离与租金关系")
    add_body_text(doc, "距离地铁站越近的房屋数量越多，0-1km范围内的房屋占比最大，说明地铁周边是房屋租赁的热门区域。")
    add_body_text(doc, "租金与地铁距离呈负相关：距离越近，租金总体越高。交通便利性是租客选择房屋的重要考量因素，因此地铁周边房屋具有较高的租金溢价。")
    add_image_with_caption(doc, "fig_05_metro_distance.png", "图4-5 租金与离地铁最近距离散点图及距离分布")
    add_image_with_caption(doc, "fig_06_metro_boxplot.png", "图4-6 地铁距离等级与租金分布箱线图")

    add_heading3(doc, "4.5.4 房屋面积与租金关系")
    add_body_text(doc, "30-60平方米的房屋数量最多，这与城市租赁市场以中小户型为主的特征一致。")
    add_body_text(doc, "房屋面积越大，租金中位数越高，面积与租金呈正相关关系。")
    add_body_text(doc, "不同行政区中，面积对租金的影响程度不同，核心城区的面积-租金弹性更大。")
    add_image_with_caption(doc, "fig_07_area.png", "图4-7 不同面积房屋数量及租金分布")
    add_image_with_caption(doc, "fig_08_district_area.png", "图4-8 不同行政区房屋面积的租金分布")

    add_heading3(doc, "4.5.5 租房类型与租金关系")
    add_body_text(doc, "整租(Whole)房屋数量多于合租(Shared)，说明市场上整租供给更为充足。")
    add_body_text(doc, "整租租金中位数和分布范围均高于合租，这与整租房屋面积较大、居住独立性更强有关。")
    add_image_with_caption(doc, "fig_09_rental_type.png", "图4-9 不同租房类型住房数量及租金分布")

    add_heading3(doc, "4.5.6 楼层位置与租金关系")
    add_body_text(doc, "低层(L)、中层(M)、高层(H)房屋数量分布相对均匀，说明各楼层位置均有充足的房源供给。")
    add_body_text(doc, "不同楼层位置的租金分布差异不大，楼层对租金的影响相对有限。")
    add_image_with_caption(doc, "fig_10_floor.png", "图4-10 不同楼层位置租屋数量及租金分布")

    add_heading3(doc, "4.5.7 有无电梯与租金关系")
    add_body_text(doc, "有电梯的房屋数量多于无电梯房屋，这与城市高层建筑比例较高有关。")
    add_body_text(doc, "有电梯房屋的租金中位数略高于无电梯房屋，电梯作为便利性设施对租金有一定的正向影响。")
    add_image_with_caption(doc, "fig_11_elevator.png", "图4-11 有无电梯租屋数量及租金分布")

    add_heading3(doc, "4.5.8 最高楼层与租金关系")
    add_body_text(doc, "1-10层的低层建筑数量最多，这与城市建筑结构中多层住宅占比较高有关。")
    add_body_text(doc, "高层建筑（20层以上）的租金中位数略高，可能因为高层建筑通常配备电梯且建筑品质较好。")
    add_image_with_caption(doc, "fig_12_max_floor.png", "图4-12 房屋最高楼层分布及租金分布")

    add_heading2(doc, "4.6 作业新增可视化分析")

    add_heading3(doc, "4.6.1 地铁距离等级分析（基于house_cleaned2）")
    add_body_text(doc, "0-1km范围内房屋7364套，占比最大，说明大部分房源集中在地铁周边1公里范围内。")
    add_body_text(doc, "1-2km范围1710套，2-3km范围607套，3km以上558套，房屋数量随地铁距离增加而递减。")
    add_body_text(doc, "距离越近租金总体更高，距离越远租金中位数呈下降趋势，进一步验证了地铁便利性对租金的正向影响。")
    add_image_with_caption(doc, "fig_13_homework_metro.png", "图4-13 不同距离等级房屋数量占比及租金分布")

    add_heading3(doc, "4.6.2 四合一组合图分析（基于house_cleaned2）")
    add_body_text(doc, "行政区平均租金：城区B最高（约4923.5元），城区J最低（约2062.7元），城区间租金差异显著。")
    add_body_text(doc, "租房类型：整租租金显著高于合租，整租的租金分布范围也更广。")
    add_body_text(doc, "电梯：有电梯房屋租金分布更集中且中位数更高，无电梯房屋租金分布更分散。")
    add_body_text(doc, "楼层：L/M/H三个楼层位置的租金密度曲线形态相似，峰值均在低租金区间，楼层对租金的影响相对较小。")
    add_image_with_caption(doc, "fig_14_homework_four.png", "图4-14 行政区/租房类型/电梯/楼层多维度租金分析")


def chapter5(doc):
    doc.add_page_break()
    add_heading1(doc, "第五章 模型及实验结果")

    add_heading2(doc, "5.1 特征工程")

    add_heading3(doc, "5.1.1 聚合特征构造")
    add_body_text(doc, "行政区租屋数量/间：统计每个行政区的房屋数量，反映各区的租赁市场供给规模。")
    add_body_text(doc, "小区租屋平均面积/平方米：计算每个社区ID的平均房屋面积，反映社区内房屋的面积特征。")
    add_body_text(doc, "行政区租屋平均面积/平方米：计算每个行政区的平均房屋面积，反映各区房屋面积的整体水平。")

    add_heading3(doc, "5.1.2 相关性分析")
    add_body_text(doc, "通过相关性热力图分析各数值特征与租金之间的相关关系。房屋面积与租金呈较强正相关，面积越大的房屋租金越高。距离与租金呈负相关，距离地铁站越远租金越低。聚合特征与租金存在一定相关性，可以作为有效的预测特征。")
    add_image_with_caption(doc, "fig_15_correlation.png", "图5-1 数值特征相关性热力图")
    add_image_with_caption(doc, "fig_16_correlation_coolwarm.png", "图5-2 含独热编码特征的相关性热力图")

    add_heading2(doc, "5.2 数据变换")
    add_body_text(doc, "对租金进行对数化处理（np.log1p），使分布更接近正态分布，有利于回归模型的训练和预测。")
    add_body_text(doc, "对分类变量（行政区、租房类型、楼层、是否有电梯）进行独热编码，将类别信息转化为数值特征，便于模型处理。")
    add_body_text(doc, "对数值特征进行标准化（StandardScaler），消除不同特征量纲差异的影响，使各特征在模型训练中具有同等重要性。")
    add_body_text(doc, "按照8:2比例划分训练集和测试集（random_state=1024），确保实验结果的可复现性。")

    add_heading2(doc, "5.3 模型训练与评估")

    add_heading3(doc, "5.3.1 原始LinearSVR模型")
    add_body_text(doc, "使用LinearSVR默认参数训练，评估指标（还原后）如下：")
    add_body_text(doc, "均方误差（MSE）：444378.65")
    add_body_text(doc, "平均绝对误差（MAE）：410.50")
    add_body_text(doc, "R²值：0.886")
    add_body_text(doc, "训练集得分：0.892")
    add_body_text(doc, "测试集得分：0.896")

    add_heading3(doc, "5.3.2 作业模型对比（LinearSVR vs SVR_rbf）")
    add_body_text(doc, "使用相同特征工程和数据划分方式，对聚合特征进行StandardScaler标准化。模型对比结果（还原后）如下：")

    model_data = [
        ["模型", "MSE", "MAE", "R²"],
        ["LinearSVR", "805096.5", "610.63", "0.794"],
        ["SVR(kernel='rbf')", "1019651.0", "642.73", "0.739"],
    ]
    table = doc.add_table(rows=len(model_data), cols=4, style="Table Grid")
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row_data in enumerate(model_data):
        for j, cell_text in enumerate(row_data):
            cell = table.cell(i, j)
            cell.text = ""
            p = cell.paragraphs[0]
            run = p.add_run(cell_text)
            run.font.name = "宋体"
            run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
            run.font.size = Pt(10.5)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if i == 0:
                run.font.bold = True
                set_cell_shading(cell, "D9E2F3")
    doc.add_paragraph()

    add_body_text(doc, "结论：LinearSVR在该数据集上表现优于SVR(kernel='rbf')，R²值更高（0.794 > 0.739），MSE和MAE更低。LinearSVR的线性核函数更适合本数据集中特征与租金之间的线性关系，而SVR的RBF核函数可能需要更精细的参数调优才能发挥更好的效果。")

    add_heading2(doc, "5.4 模型结果分析")
    add_body_text(doc, "LinearSVR模型R²达到0.886，说明模型能解释约88.6%的租金变异，具有较好的预测能力。")
    add_body_text(doc, "作业对比实验中LinearSVR的R²为0.794，低于原始模型，可能是因为特征工程方式不同，包括聚合特征的构造方式和标准化处理等差异。")
    add_body_text(doc, "SVR(kernel='rbf')在该数据集上表现较差，可能需要更精细的参数调优，如调整C值和gamma值等超参数。")
    add_body_text(doc, "租金预测的主要影响因素：房屋面积、行政区、地铁距离、租房类型。这些因素在探索性分析中已显示出与租金的显著相关性，在模型中也贡献了较大的预测权重。")


def chapter6(doc):
    doc.add_page_break()
    add_heading1(doc, "第六章 结论与展望")

    add_heading2(doc, "6.1 主要结论")
    add_body_text(doc, "行政区是影响租金的最重要因素之一，核心城区租金显著高于外围城区。城区B平均租金最高，城区J平均租金最低，城区间租金差异可达2倍以上。")
    add_body_text(doc, "地铁距离对租金有显著影响，距离地铁站越近租金越高。0-1km范围内的房屋租金中位数明显高于3km以上的房屋，交通便利性是重要的租金溢价因素。")
    add_body_text(doc, "房屋面积与租金呈正相关，面积越大租金越高。30-60平方米的房屋数量最多，是租赁市场的主力户型。")
    add_body_text(doc, "整租租金显著高于合租，整租房屋面积更大、居住独立性更强，因此租金水平整体偏高。")
    add_body_text(doc, "有电梯的房屋租金略高于无电梯房屋，电梯作为便利性设施对租金有一定的正向影响。")
    add_body_text(doc, "楼层位置对租金影响相对较小，L/M/H三个楼层位置的租金分布差异不大。")

    add_heading2(doc, "6.2 模型评价")
    add_body_text(doc, "LinearSVR模型在租金预测任务中表现良好，R²达到0.886，说明模型能够解释大部分租金变异。")
    add_body_text(doc, "在作业对比实验中，LinearSVR优于SVR(kernel='rbf')，R²分别为0.794和0.739，表明线性模型在本数据集上更具优势。")
    add_body_text(doc, "模型仍存在一定误差，MAE约410-610元，对于高租金房屋的预测精度有待提升。高租金房屋数量较少，模型在训练时对这部分样本的学习不够充分。")

    add_heading2(doc, "6.3 研究局限性")
    add_body_text(doc, "数据仅来自单一城市，结论的普适性有待验证。不同城市的租赁市场特征可能存在显著差异，模型在其他城市的适用性需要进一步检验。")
    add_body_text(doc, "未考虑房屋装修程度、房龄、周边配套设施等重要因素，这些因素可能对租金有显著影响，其缺失可能导致模型预测精度受限。")
    add_body_text(doc, "模型参数未进行系统调优，可能存在次优参数设置，影响了模型的预测性能。")
    add_body_text(doc, "地铁距离计算基于直线距离，未考虑实际步行距离，可能高估了部分房屋的地铁便利性。")

    add_heading2(doc, "6.4 未来展望")
    add_body_text(doc, "引入更多特征维度，如POI数据（兴趣点）、房龄、装修程度、周边配套设施等，丰富模型的输入信息，提升预测精度。")
    add_body_text(doc, "尝试更多先进模型，如XGBoost、LightGBM、神经网络等，对比不同模型的预测性能，寻找最优模型。")
    add_body_text(doc, "进行系统的超参数调优，使用网格搜索、随机搜索或贝叶斯优化等方法，寻找模型的最优参数组合。")
    add_body_text(doc, "考虑空间自相关性，引入空间计量模型，捕捉租金在空间上的依赖关系，提升模型对空间效应的建模能力。")
    add_body_text(doc, "扩展到多城市对比分析，研究不同城市租赁市场的异同，为跨城市的租金预测提供参考。")


def main():
    doc = Document()
    setup_page(doc)
    create_cover(doc)
    create_toc(doc)
    chapter1(doc)
    chapter2(doc)
    chapter3(doc)
    chapter4(doc)
    chapter5(doc)
    chapter6(doc)
    doc.save(OUTPUT_PATH)
    print(f"报告已生成: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
