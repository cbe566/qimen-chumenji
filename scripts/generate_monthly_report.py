#!/usr/bin/env python3
"""
三合一月運報告 PDF 生成器（八字+紫微+奇門遁甲）
v2.0 — 全方位運勢分析+出門訣改運方案
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle, Paragraph,
                                 Spacer, PageBreak, HRFlowable, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Chinese', '/Library/Fonts/Arial Unicode.ttf'))

# === 顏色系統 ===
C_PRIMARY = colors.HexColor('#1a3a5c')    # 深藍（主標題）
C_GOLD = colors.HexColor('#b8860b')       # 金色（吉利/財運）
C_RED = colors.HexColor('#c0392b')        # 紅色（警示）
C_GREEN = colors.HexColor('#1a8a4a')      # 綠色（健康）
C_PURPLE = colors.HexColor('#6c3483')     # 紫色（紫微）
C_BLUE = colors.HexColor('#2471a3')       # 藍色（八字）
C_BG_LIGHT = colors.HexColor('#f8f9fa')   # 淺灰背景
C_BG_GOLD = colors.HexColor('#fef9e7')    # 淺金背景
C_BG_BLUE = colors.HexColor('#eaf2f8')    # 淺藍背景
C_BG_GREEN = colors.HexColor('#eafaf1')   # 淺綠背景
C_BG_PURPLE = colors.HexColor('#f5eef8')  # 淺紫背景

def make_styles():
    s = getSampleStyleSheet()
    s.add(ParagraphStyle(name='Cover', fontName='Chinese', fontSize=26, leading=36, alignment=1, spaceAfter=4*mm, textColor=C_PRIMARY))
    s.add(ParagraphStyle(name='CoverSub', fontName='Chinese', fontSize=13, leading=18, alignment=1, spaceAfter=6*mm, textColor=colors.HexColor('#555')))
    s.add(ParagraphStyle(name='H1', fontName='Chinese', fontSize=16, leading=24, spaceAfter=4*mm, spaceBefore=8*mm, textColor=C_PRIMARY))
    s.add(ParagraphStyle(name='H2', fontName='Chinese', fontSize=13, leading=20, spaceAfter=3*mm, spaceBefore=5*mm, textColor=C_PRIMARY))
    s.add(ParagraphStyle(name='H3', fontName='Chinese', fontSize=11, leading=17, spaceAfter=2*mm, spaceBefore=3*mm, textColor=colors.HexColor('#2c3e50')))
    s.add(ParagraphStyle(name='Body', fontName='Chinese', fontSize=9.5, leading=15, spaceAfter=2*mm))
    s.add(ParagraphStyle(name='BodyBold', fontName='Chinese', fontSize=9.5, leading=15, spaceAfter=2*mm, textColor=C_RED))
    s.add(ParagraphStyle(name='Small', fontName='Chinese', fontSize=8, leading=12, textColor=colors.grey))
    s.add(ParagraphStyle(name='Quote', fontName='Chinese', fontSize=9, leading=14, leftIndent=8*mm, textColor=C_PRIMARY, backColor=C_BG_BLUE, borderPadding=6))
    s.add(ParagraphStyle(name='Gold', fontName='Chinese', fontSize=10, leading=15, textColor=C_GOLD, spaceAfter=2*mm))
    s.add(ParagraphStyle(name='ScoreHigh', fontName='Chinese', fontSize=11, leading=16, textColor=C_GOLD))
    s.add(ParagraphStyle(name='TagBazi', fontName='Chinese', fontSize=8, leading=12, textColor=colors.white, backColor=C_BLUE, borderPadding=3))
    s.add(ParagraphStyle(name='TagZiwei', fontName='Chinese', fontSize=8, leading=12, textColor=colors.white, backColor=C_PURPLE, borderPadding=3))
    s.add(ParagraphStyle(name='TagQimen', fontName='Chinese', fontSize=8, leading=12, textColor=colors.white, backColor=C_GREEN, borderPadding=3))
    return s

def colored_box(elements, styles, title, content_lines, bg_color, border_color, title_color=C_PRIMARY):
    """建立帶色塊的資訊框"""
    box_data = [[Paragraph(f'<b>{title}</b>', ParagraphStyle(name='_bt', fontName='Chinese', fontSize=10, leading=15, textColor=title_color))]]
    for line in content_lines:
        box_data.append([Paragraph(line, ParagraphStyle(name='_bl', fontName='Chinese', fontSize=9, leading=14))])
    t = Table(box_data, colWidths=[430])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_color),
        ('BOX', (0,0), (-1,-1), 1.5, border_color),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (0,0), 8),
        ('BOTTOMPADDING', (0,-1), (-1,-1), 8),
    ]))
    elements.append(t)
    elements.append(Spacer(1, 3*mm))

def score_bar_text(score, max_score=200):
    """分數視覺化文字"""
    stars = int(score / 30)  # 每30分一顆星
    stars = min(stars, 5)
    return '★' * stars + '☆' * (5 - stars) + f'  {score}分'

# ========================================================
# 何宣逸 農曆三月 三合一月報
# ========================================================

output_path = '/Users/jamie/Desktop/Claude-奇門遁甲出門訣/qimen-dunjia/cases/2026/何宣逸_三合一月運報告_農曆三月.pdf'
doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=18*mm, bottomMargin=15*mm, leftMargin=16*mm, rightMargin=16*mm)
S = make_styles()
el = []

# ===================== 封面 =====================
el.append(Spacer(1, 15*mm))

# 頂部色帶
header_data = [['  三合一月運報告  |  八字 + 紫微斗數 + 奇門遁甲  ']]
header_t = Table(header_data, colWidths=[430])
header_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 10),
    ('BACKGROUND', (0,0), (-1,-1), C_PRIMARY),
    ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
]))
el.append(header_t)
el.append(Spacer(1, 12*mm))

el.append(Paragraph('何宣逸', S['Cover']))
el.append(Paragraph('農曆三月運勢分析與改運方案', S['Cover']))
el.append(Paragraph('2026年4月17日 ～ 5月16日（壬辰月）', S['CoverSub']))
el.append(Spacer(1, 8*mm))

# 客戶資訊表
info_data = [
    ['姓名', '何宣逸（庚午年，國曆1990/10/12 戌時）'],
    ['八字', '庚午年 丙戌月 庚戌日 丙戌時　日主：庚金'],
    ['紫微', '土五局　命宮天府得（亥宮）　福德武曲+貪狼廟'],
    ['住址', '香港啟德沐寧街8號5座10樓F室'],
    ['本月需求', '正財運、工作運、貴人運'],
    ['分析範圍', '農曆三月（壬辰月），掃描60個盤面'],
    ['年命宮', '離九宮（午年生，火）'],
]
info_t = Table(info_data, colWidths=[75, 355])
info_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
    ('BACKGROUND', (0,0), (0,-1), C_BG_BLUE),
    ('TEXTCOLOR', (0,0), (0,-1), C_PRIMARY),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#bdc3c7')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LEFTPADDING', (0,0), (-1,-1), 8), ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5),
]))
el.append(info_t)
el.append(Spacer(1, 8*mm))
el.append(Paragraph('報告生成日期：2026年3月28日', S['Small']))
el.append(PageBreak())

# ===================== 本月運勢總覽（儀表板） =====================
el.append(Paragraph('一、本月運勢總覽', S['H1']))

# 運勢儀表板
dashboard_data = [
    ['項目', '評級', '八字依據', '紫微依據', '綜合建議'],
    ['財運', '★★★★☆ 佳', '壬辰月＝食神月\n食神生財，利正財', '福德宮武曲+貪狼廟\n財星旺', '本月財運不錯，食神生財格局。\n建議積極把握投資機會。'],
    ['事業', '★★★☆☆ 平', '丙午流年七殺透\n官殺混雜有壓力', '遷移宮紫微+七殺\n外出有貴人但帶壓力', '事業有壓力但也有機會。\n注意上司關係。'],
    ['健康', '★★★★☆ 佳', '食神月洩秀得宜\n身心舒暢', '疾厄宮本月無煞星\n無大礙', '本月健康良好。\n適合運動養生。'],
    ['人際', '★★★★★ 優', '食神主人緣好\n善於表達', '命宮天府得地\n穩重得人信任', '人際關係是本月最大優勢。\n多社交、多結識貴人。'],
]
dash_t = Table(dashboard_data, colWidths=[42, 72, 95, 95, 126])
dash_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 7.5),
    ('BACKGROUND', (0,0), (-1,0), C_PRIMARY),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#bdc3c7')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, C_BG_LIGHT]),
    ('LEFTPADDING', (0,0), (-1,-1), 4), ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
el.append(dash_t)
el.append(Spacer(1, 5*mm))

# 本月關鍵詞
colored_box(el, S, '本月關鍵詞', [
    '<b>食神生財</b> — 八字壬辰月，壬為庚金的食神，食神是生財的橋樑，本月利正財收入。',
    '<b>月時同吉</b> — 奇門月盤生門旺態在乾六宮（西北），時盤多次與月盤同吉，能量疊加。',
    '<b>天府坐命</b> — 紫微命宮天府得地，天府為財庫星，本月財庫穩固，利守財生財。',
], C_BG_GOLD, C_GOLD, C_GOLD)

el.append(PageBreak())

# ===================== 八字流月分析 =====================
el.append(Paragraph('二、八字流月深度分析', S['H1']))

bazi_tag = Table([['八字分析']], colWidths=[60])
bazi_tag.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,-1), C_BLUE), ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
]))
el.append(bazi_tag)
el.append(Spacer(1, 2*mm))

el.append(Paragraph('命盤基礎', S['H2']))
bazi_data = [
    ['', '年柱', '月柱', '日柱', '時柱'],
    ['天干', '庚（比肩）', '丙（七殺）', '庚（日主）', '丙（七殺）'],
    ['地支', '午（正官）', '戌（偏印）', '戌（偏印）', '戌（偏印）'],
]
bt = Table(bazi_data, colWidths=[45, 90, 90, 90, 90])
bt.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
    ('BACKGROUND', (0,0), (-1,0), C_BLUE), ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('BACKGROUND', (0,0), (0,-1), C_BG_BLUE),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#85929e')),
    ('TOPPADDING', (0,0), (-1,-1), 5), ('BOTTOMPADDING', (0,0), (-1,-1), 5),
]))
el.append(bt)
el.append(Spacer(1, 3*mm))

el.append(Paragraph('日主分析：庚金，陽金，如刀劍之金，剛毅果斷。命局丙火七殺三透，殺重需印化，偏印戌土三見為用。', S['Body']))
el.append(Spacer(1, 2*mm))

el.append(Paragraph('本月流月：壬辰（農曆三月）', S['H2']))
colored_box(el, S, '壬辰月分析（食神月）', [
    '壬 = 庚金的<b>食神</b>　　辰 = 土（偏印庫）',
    '',
    '<b>食神月的含義：</b>',
    '• 食神是「我生者」，代表才華表達、口才、人緣、創造力',
    '• 食神生財：食神 → 生偏財/正財，是間接求財的最佳管道',
    '• 食神制殺：命局七殺重，食神可制殺，本月壓力減輕',
    '',
    '<b>辰土的作用：</b>',
    '• 辰為偏印庫（戌的對沖），辰戌沖動印庫，利學習/考證/接收新知',
    '• 辰為水庫，壬水歸庫，食神力量先旺後收，月初宜積極行動',
], C_BG_BLUE, C_BLUE, C_BLUE)

el.append(Paragraph('全年十二流月運勢走向', S['H2']))
month_data = [
    ['月份', '月干支', '十神', '運勢', '說明'],
    ['正月', '庚寅', '比肩', '★★★', '競爭月，同行較多'],
    ['二月', '辛卯', '劫財', '★★', '破財風險，守為上'],
    ['三月', '壬辰', '食神', '★★★★', '當月！食神生財，利正財'],
    ['四月', '癸巳', '傷官', '★★★', '創意佳但易衝動'],
    ['五月', '甲午', '偏財', '★★★★★', '偏財透出，投資最佳月'],
    ['六月', '乙未', '正財', '★★★★', '正財穩定，薪資/獎金利'],
]
mt = Table(month_data, colWidths=[42, 50, 50, 65, 220])
mt.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('BACKGROUND', (0,0), (-1,0), C_BLUE), ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (3,-1), 'CENTER'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#85929e')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, C_BG_LIGHT]),
    ('BACKGROUND', (0,3), (-1,3), C_BG_GOLD),  # 高亮當月
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
el.append(mt)
el.append(PageBreak())

# ===================== 紫微流月分析 =====================
el.append(Paragraph('三、紫微斗數流月分析', S['H1']))

ziwei_tag = Table([['紫微分析']], colWidths=[60])
ziwei_tag.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,-1), C_PURPLE), ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
]))
el.append(ziwei_tag)
el.append(Spacer(1, 2*mm))

el.append(Paragraph('命盤關鍵宮位', S['H2']))
ziwei_data = [
    ['宮位', '主星', '亮度', '四化', '含義'],
    ['命宮（亥）', '天府', '得地', '—', '財庫星坐命，天生守財格'],
    ['財帛宮（未）', '（無主星）', '—', '—', '財帛無主星，借對宮紫微力量'],
    ['事業宮（丑）', '（無主星）', '—', '—', '借對宮天機力量，利策劃'],
    ['福德宮（丑）', '武曲+貪狼', '廟', '—', '福德財星極旺，內心追求財富'],
    ['遷移宮（巳）', '紫微+七殺', '旺/平', '—', '外出有帝星氣勢，但帶殺氣'],
]
zt = Table(ziwei_data, colWidths=[75, 75, 45, 40, 195])
zt.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('BACKGROUND', (0,0), (-1,0), C_PURPLE), ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#8e44ad')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, C_BG_PURPLE]),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
el.append(zt)
el.append(Spacer(1, 3*mm))

el.append(Paragraph('2026丙午年四化影響', S['H2']))
colored_box(el, S, '丙年四化飛布', [
    '<b>化祿：天同</b> → 落父母宮 — 長輩/上司對你有好感，利升遷提拔',
    '<b>化權：天機</b> → 落事業宮 — 事業有主導權，策劃能力強',
    '<b>化科：文昌</b> → 落子女宮 — 利考試、文書、學習',
    '<b>化忌：廉貞</b> → 落夫妻宮 — 注意感情關係，桃花帶刺',
    '',
    '丙年整體：事業宮得化權，工作上有話語權。但廉貞化忌入夫妻，感情需多溝通。',
], C_BG_PURPLE, C_PURPLE, C_PURPLE)

el.append(Paragraph('農曆三月（壬辰月）流月四化', S['H2']))
colored_box(el, S, '壬月四化', [
    '<b>化祿：天梁</b> → 天梁為蔭星，化祿代表有貴人庇護、逢凶化吉',
    '<b>化權：紫微</b> → 帝星得權，氣勢強，利決策和領導',
    '<b>化科：左輔</b> → 貴人星化科，有人從旁協助',
    '<b>化忌：武曲</b> → 武曲為財星化忌，本月投資需保守，不宜激進',
    '',
    '本月重點：天梁化祿+左輔化科 = 雙貴人格局。但武曲化忌提醒財務操作要謹慎。',
], C_BG_PURPLE, C_PURPLE, C_PURPLE)

el.append(PageBreak())

# ===================== 綜合運勢判斷 =====================
el.append(Paragraph('四、八字+紫微 綜合運勢判斷', S['H1']))

el.append(Paragraph('交叉驗證結果', S['H2']))
cross_data = [
    ['方面', '八字判斷', '紫微判斷', '交叉結論', '信心度'],
    ['財運', '食神生財，利正財', '武曲化忌，投資需慎', '正財佳，偏財慎', '★★★★'],
    ['事業', '食神制殺，壓力減', '天機化權入事業宮', '事業有進展', '★★★★★'],
    ['健康', '食神洩秀，身心好', '疾厄宮平靜', '健康良好', '★★★★'],
    ['人際', '食神主人緣', '天梁化祿+左輔化科', '雙貴人格局！', '★★★★★'],
    ['感情', '七殺月壓力', '廉貞化忌入夫妻', '需多溝通', '★★★'],
]
ct = Table(cross_data, colWidths=[42, 90, 90, 90, 55])
ct.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), C_PRIMARY), ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#85929e')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, C_BG_LIGHT]),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
el.append(ct)
el.append(Spacer(1, 5*mm))

colored_box(el, S, '本月綜合建議', [
    '<b>該做的：</b>',
    '• 積極社交、拓展人脈 — 食神+天梁化祿+左輔化科，三重貴人加持',
    '• 把握正財收入機會 — 食神生財格局，工作收入有望增加',
    '• 學習新技能/考證照 — 文昌化科+辰戌沖印庫，利進修',
    '• 多做出門訣沐吉氣 — 奇門生門旺態，每週2-3次效果最佳',
    '',
    '<b>不該做的：</b>',
    '• 不宜大額投資或投機 — 武曲化忌，財星受損',
    '• 不宜與伴侶起衝突 — 廉貞化忌入夫妻宮',
    '• 不宜過度消費 — 食神雖生財，但辰月土重金埋，守住成果',
], C_BG_GOLD, C_GOLD, C_GOLD)

el.append(PageBreak())

# ===================== 奇門遁甲出門訣 =====================
el.append(Paragraph('五、奇門遁甲出門訣改運方案', S['H1']))

qimen_tag = Table([['奇門遁甲']], colWidths=[60])
qimen_tag.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,-1), C_GREEN), ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
]))
el.append(qimen_tag)
el.append(Spacer(1, 2*mm))

el.append(Paragraph('月盤分析：壬辰月 陰6局', S['H2']))
el.append(Paragraph('月盤最佳方位：<b>乾六宮（西北，315°）</b> — 生門旺態，85分', S['Body']))
el.append(Paragraph('從啟德出發：西北方 ≈ 九龍城/黃大仙方向', S['Body']))
el.append(Spacer(1, 3*mm))

el.append(Paragraph('Top 5 黃金吉時', S['H2']))
top5_data = [
    ['排名', '日期', '時間', '方位', '分數', '門+星+神', '補運類型', '月時同吉'],
    ['1', '5/7（四）', '21:00', '西北', '150', '生門+天任+六合+玉女守門', '正財/人脈', '🌟'],
    ['2', '5/1（五）', '23:00', '西北', '135', '生門+天任+九天+神遁格', '財運突破', '🌟'],
    ['3', '4/17（五）', '21:00', '西北', '125', '生門+天任天禽+值符+驛馬', '貴人送財', '🌟'],
    ['4', '5/11（一）', '23:00', '西北', '125', '生門+天任天禽+值符+驛馬', '貴人送財', '🌟'],
    ['5', '5/4（一）', '23:00', '西北', '105', '開門+天心+太陰+玉女守門', '工作運', '🌟'],
]
t5 = Table(top5_data, colWidths=[28, 52, 32, 32, 30, 130, 60, 40])
t5_style = [
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), C_GREEN), ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (5,1), (5,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, C_GREEN),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, C_BG_GREEN]),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]
for i in range(1, 4):
    t5_style.append(('BACKGROUND', (0,i), (-1,i), C_BG_GOLD))
t5t = Table(top5_data, colWidths=[28, 52, 32, 32, 30, 130, 60, 40])
t5t.setStyle(TableStyle(t5_style))
el.append(t5t)
el.append(Spacer(1, 3*mm))

el.append(Paragraph('出門訣標準流程', S['H2']))
steps = [
    '1. 在指定吉時從住家（啟德沐寧街8號5座10樓F室）出發',
    '2. 朝<b>西北方</b>前行（約九龍城/黃大仙方向）',
    '3. 到達目的地後<b>停留靜心 40 分鐘</b>，充分吸收吉氣',
    '4. 40 分鐘後，即可自由活動或返家',
]
for s in steps:
    el.append(Paragraph(s, S['Body']))
el.append(Spacer(1, 3*mm))

# 奇門+八字+紫微 交叉建議
colored_box(el, S, '三合一改運策略', [
    '<b>5/7（四）21:00 — 全月最強時辰</b>',
    '八字：食神月+玉女守門，人緣財雙旺',
    '紫微：天梁化祿（貴人庇護）+ 左輔化科（有人協助）',
    '奇門：生門+天任+六合+月時同吉+驛馬 = 150分',
    '→ 建議：當晚出門沐吉氣後，安排重要社交活動或商業洽談',
    '',
    '<b>5/1（五）23:00 — 財運突破時辰</b>',
    '八字：食神生財，利投資佈局',
    '紫微：注意武曲化忌，投資要保守',
    '奇門：神遁格（頂級吉格）+月時同吉',
    '→ 建議：適合做財務規劃，但不宜大額投機。穩健投資為佳。',
], C_BG_GREEN, C_GREEN, C_GREEN)

el.append(PageBreak())

# ===================== 按需求分類建議 =====================
el.append(Paragraph('六、按需求分類改運建議', S['H1']))

el.append(Paragraph('正財運', S['H2']))
colored_box(el, S, '正財運策略', [
    '<b>八字：</b>食神月利正財，工作收入有望增加。食神生偏財，也利副業。',
    '<b>紫微：</b>福德宮武曲+貪狼廟旺，內心求財動力強。但武曲化忌提醒穩健。',
    '<b>奇門首選：</b>5/7（四）21:00 西北 150分（生門+六合+玉女守門）',
    '<b>奇門次選：</b>4/17（五）21:00 西北 125分（生門+值符=大貴人送財）',
    '',
    '<b>行動建議：</b>積極爭取工作表現，利升職加薪。副業收入也有望增加。',
], C_BG_GOLD, C_GOLD, C_GOLD)

el.append(Paragraph('工作運', S['H2']))
colored_box(el, S, '工作運策略', [
    '<b>八字：</b>食神制殺，命局七殺壓力被食神化解，本月工作順暢。',
    '<b>紫微：</b>天機化權入事業宮，有主導權和決策力。',
    '<b>奇門首選：</b>5/4（一）23:00 西北 105分（開門+天心+太陰+玉女守門）',
    '',
    '<b>行動建議：</b>大膽提出方案和建議，本月領導力強，利主導項目。',
], C_BG_BLUE, C_BLUE, C_BLUE)

el.append(Paragraph('貴人運', S['H2']))
colored_box(el, S, '貴人運策略', [
    '<b>八字：</b>食神主人緣，說話得體有魅力，自然吸引貴人。',
    '<b>紫微：</b>天梁化祿+左輔化科 = 雙貴人格局，難得！',
    '<b>奇門首選：</b>4/17（五）21:00 西北（值符=大貴人送財）',
    '<b>奇門次選：</b>5/11（一）23:00 西北（值符+天任天禽+驛馬）',
    '',
    '<b>行動建議：</b>本月是拓展人脈的黃金期。多參加社交活動，積極與人交流。',
], C_BG_PURPLE, C_PURPLE, C_PURPLE)

el.append(PageBreak())

# ===================== 每週行動計劃 =====================
el.append(Paragraph('七、每週出門訣行動計劃', S['H1']))

weeks = [
    ('第一週 4/17-4/23', [
        ['4/17（五）', '21:00', '西北', '★★★★★', '農曆三月第一天！大貴人送財'],
        ['4/19（日）', '21:00', '西北', '★★★', '週日補運'],
        ['4/22（三）', '21:00', '西南', '★★★★', '開門+天心+九天，工作運'],
    ]),
    ('第二週 4/24-4/30', [
        ['4/27（一）', '21:00', '西南', '★★★', '開門+天心，工作運'],
        ['4/30（四）', '21:00', '北', '★★★', '生門+天任+九天'],
    ]),
    ('第三週 5/1-5/7', [
        ['5/1（五）', '23:00', '西北', '★★★★★', '神遁格！財運突破'],
        ['5/2（六）', '21:00', '西北', '★★★★', '生門+天任+玄武'],
        ['5/4（一）', '23:00', '西北', '★★★★', '開門+天心+太陰，工作運最佳'],
        ['5/7（四）', '21:00', '西北', '★★★★★', '全月最強！150分'],
    ]),
    ('第四週 5/8-5/16', [
        ['5/11（一）', '23:00', '西北', '★★★★★', '大貴人送財（值符+驛馬）'],
        ['5/12（二）', '21:00', '西北', '★★★★', '生門+天任+九地'],
        ['5/16（六）', '23:00', '西北', '★★★★', '農曆三月最後機會'],
    ]),
]

for week_title, rows in weeks:
    el.append(Paragraph(week_title, S['H3']))
    w_data = [['日期', '出門', '方位', '推薦', '備註']] + rows
    wt = Table(w_data, colWidths=[58, 38, 40, 60, 230])
    wt_style = [
        ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
        ('BACKGROUND', (0,0), (-1,0), C_PRIMARY), ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('ALIGN', (0,0), (3,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
        ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#85929e')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, C_BG_LIGHT]),
        ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]
    for i, r in enumerate(rows, 1):
        if '★★★★★' in r[3]:
            wt_style.append(('BACKGROUND', (0,i), (-1,i), C_BG_GOLD))
    wt2 = Table(w_data, colWidths=[58, 38, 40, 60, 230])
    wt2.setStyle(TableStyle(wt_style))
    el.append(wt2)
    el.append(Spacer(1, 2*mm))

el.append(PageBreak())

# ===================== 重要提醒 =====================
el.append(Paragraph('八、重要提醒', S['H1']))
reminders = [
    '<b>5/7（四）和 5/1（五）</b>是全月最強的兩天，務必把握。',
    '本月是<b>食神生財月</b>，正財運佳。但紫微武曲化忌提醒<b>投資要保守穩健</b>。',
    '<b>雙貴人格局</b>（天梁化祿+左輔化科）難得，多社交、多結識新朋友。',
    '西北方是本月主力方位，從啟德出發約九龍城/黃大仙方向。',
    '出門時間是「出發時間」，在指定時辰開始時出門最佳。',
    '每週至少出門沐吉氣 2-3 次，<b>持續累積效果最佳</b>。',
    '感情方面需注意：廉貞化忌入夫妻宮，<b>多溝通、少爭執</b>。',
    '下月（癸巳月＝傷官月）壓力會增加，建議本月多儲備能量。',
]
for i, r in enumerate(reminders, 1):
    el.append(Paragraph(f'{i}. {r}', S['Body']))

el.append(Spacer(1, 10*mm))

# 底部
footer_data = [['本報告結合八字四柱推命、紫微斗數、奇門遁甲三大命理系統交叉分析。\n聲明：本分析僅為基於傳統命理理論的參考建議，不構成任何投資或財務建議。\n報告生成時間：2026-03-28 ｜ 三合一命理分析系統']]
ft = Table(footer_data, colWidths=[430])
ft.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 7.5),
    ('TEXTCOLOR', (0,0), (-1,-1), colors.grey),
    ('BACKGROUND', (0,0), (-1,-1), C_BG_LIGHT),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('TOPPADDING', (0,0), (-1,-1), 8), ('BOTTOMPADDING', (0,0), (-1,-1), 8),
]))
el.append(ft)

doc.build(el)
print(f"PDF 已生成：{output_path}")
