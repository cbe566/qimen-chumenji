#!/usr/bin/env python3
"""
三合一月運報告 PDF 生成器 v3.0
精美版 — 自適應列寬、Paragraph 換行、隱私合規
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle, Paragraph,
                                 Spacer, PageBreak, HRFlowable, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('CN', '/Library/Fonts/Arial Unicode.ttf'))

# === 色彩系統 ===
C = {
    'primary': colors.HexColor('#1a3a5c'),
    'gold': colors.HexColor('#b8860b'),
    'red': colors.HexColor('#c0392b'),
    'green': colors.HexColor('#1a8a4a'),
    'purple': colors.HexColor('#6c3483'),
    'blue': colors.HexColor('#2471a3'),
    'bg': colors.HexColor('#f8f9fa'),
    'bg_gold': colors.HexColor('#fef9e7'),
    'bg_blue': colors.HexColor('#eaf2f8'),
    'bg_green': colors.HexColor('#eafaf1'),
    'bg_purple': colors.HexColor('#f5eef8'),
    'border': colors.HexColor('#bdc3c7'),
    'text': colors.HexColor('#2c3e50'),
    'grey': colors.HexColor('#7f8c8d'),
}

def make_styles():
    s = getSampleStyleSheet()
    defs = {
        'Cover':     dict(fontSize=26, leading=36, alignment=1, spaceAfter=4*mm, textColor=C['primary']),
        'CoverSub':  dict(fontSize=12, leading=18, alignment=1, spaceAfter=6*mm, textColor=C['grey']),
        'H1':        dict(fontSize=16, leading=24, spaceAfter=4*mm, spaceBefore=8*mm, textColor=C['primary']),
        'H2':        dict(fontSize=13, leading=20, spaceAfter=3*mm, spaceBefore=5*mm, textColor=C['primary']),
        'H3':        dict(fontSize=11, leading=17, spaceAfter=2*mm, spaceBefore=3*mm, textColor=C['text']),
        'Body':      dict(fontSize=9.5, leading=15, spaceAfter=2*mm, textColor=C['text']),
        'BodyRed':   dict(fontSize=9.5, leading=15, spaceAfter=2*mm, textColor=C['red']),
        'Small':     dict(fontSize=8, leading=12, textColor=C['grey']),
        'BulletItem':dict(fontSize=9.5, leading=15, spaceAfter=1.5*mm, leftIndent=6*mm, textColor=C['text']),
        'CellText':  dict(fontSize=8, leading=12, textColor=C['text']),
        'CellSmall': dict(fontSize=7.5, leading=11, textColor=C['text']),
        'CellBold':  dict(fontSize=8, leading=12, textColor=C['primary']),
    }
    for name, kw in defs.items():
        s.add(ParagraphStyle(name=name, fontName='CN', **kw))
    return s

# === 表格工具 ===
def P(text, style_name='CellText', styles=None):
    """建立 Paragraph（用於表格內自動換行）"""
    return Paragraph(str(text), styles[style_name])

def smart_table(el, headers, rows, col_widths, header_color=None, styles=None, highlight_rows=None):
    """智能表格：自訂列寬 + Paragraph 換行"""
    hc = header_color or C['primary']
    hl = highlight_rows or []

    # 轉換 header
    h_row = [Paragraph(str(h), ParagraphStyle(name='_h', fontName='CN', fontSize=8, leading=12, textColor=colors.white))
             for h in headers]

    # 轉換 rows
    p_rows = []
    for row in rows:
        p_row = [P(cell, 'CellText', styles) for cell in row]
        p_rows.append(p_row)

    data = [h_row] + p_rows
    t = Table(data, colWidths=col_widths, repeatRows=1)

    ts = [
        ('FONTNAME', (0,0), (-1,-1), 'CN'),
        ('BACKGROUND', (0,0), (-1,0), hc),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, C['border']),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, C['bg']]),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]
    for i in hl:
        ts.append(('BACKGROUND', (0, i+1), (-1, i+1), C['bg_gold']))

    t.setStyle(TableStyle(ts))
    el.append(t)
    el.append(Spacer(1, 3*mm))

def info_box(el, title, lines, bg_color, border_color, title_color, styles):
    """帶色框的資訊區塊"""
    content = f'<b>{title}</b><br/><br/>' + '<br/>'.join(lines)
    p = Paragraph(content, ParagraphStyle(
        name='_box', fontName='CN', fontSize=9, leading=14.5,
        textColor=C['text'], borderPadding=10
    ))
    t = Table([[p]], colWidths=[480])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_color),
        ('BOX', (0,0), (-1,-1), 2, border_color),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    el.append(t)
    el.append(Spacer(1, 4*mm))

# ============================================================
# 何宣逸示範
# ============================================================
output = '/Users/jamie/Desktop/Claude-奇門遁甲出門訣/qimen-dunjia/cases/2026/何宣逸_三合一月運報告_v3.pdf'
doc = SimpleDocTemplate(output, pagesize=A4,
    topMargin=18*mm, bottomMargin=15*mm, leftMargin=15*mm, rightMargin=15*mm)
S = make_styles()
el = []
W = 480  # 可用寬度

# ==================== 封面 ====================
el.append(Spacer(1, 12*mm))

# 品牌色帶
brand = Table([['三 合 一 月 運 報 告']], colWidths=[W])
brand.setStyle(TableStyle([
    ('FONTNAME',(0,0),(-1,-1),'CN'), ('FONTSIZE',(0,0),(-1,-1),12),
    ('BACKGROUND',(0,0),(-1,-1), C['primary']),
    ('TEXTCOLOR',(0,0),(-1,-1), colors.white),
    ('ALIGN',(0,0),(-1,-1),'CENTER'),
    ('TOPPADDING',(0,0),(-1,-1),10), ('BOTTOMPADDING',(0,0),(-1,-1),10),
]))
el.append(brand)

# 副品牌
sub_brand = Table([['八字四柱推命　＋　紫微斗數　＋　奇門遁甲']], colWidths=[W])
sub_brand.setStyle(TableStyle([
    ('FONTNAME',(0,0),(-1,-1),'CN'), ('FONTSIZE',(0,0),(-1,-1),9),
    ('BACKGROUND',(0,0),(-1,-1), C['gold']),
    ('TEXTCOLOR',(0,0),(-1,-1), colors.white),
    ('ALIGN',(0,0),(-1,-1),'CENTER'),
    ('TOPPADDING',(0,0),(-1,-1),6), ('BOTTOMPADDING',(0,0),(-1,-1),6),
]))
el.append(sub_brand)
el.append(Spacer(1, 15*mm))

el.append(Paragraph('何宣逸', S['Cover']))
el.append(Spacer(1, 3*mm))
el.append(Paragraph('農曆三月 運勢分析與改運方案', ParagraphStyle(
    name='_ct2', fontName='CN', fontSize=18, leading=26, alignment=1, textColor=C['primary'])))
el.append(Spacer(1, 2*mm))
el.append(Paragraph('2026年4月17日 ～ 5月16日（壬辰月）', S['CoverSub']))
el.append(Spacer(1, 10*mm))

# 個人資料表
info_data = [
    [P('生辰','CellBold',S), P('國曆1990年10月12日 戌時（庚午年）','CellText',S)],
    [P('八字','CellBold',S), P('庚午　丙戌　庚戌　丙戌　｜　日主：庚金（偏強）','CellText',S)],
    [P('紫微','CellBold',S), P('土五局　命宮天府得（亥宮）｜　福德武曲+貪狼廟','CellText',S)],
    [P('用神','CellBold',S), P('壬癸水（食傷洩秀）、甲乙木（財星耗身）','CellText',S)],
    [P('住址','CellBold',S), P('香港啟德沐寧街8號5座10樓F室','CellText',S)],
    [P('需求','CellBold',S), P('正財運、工作運、貴人運','CellText',S)],
    [P('年命宮','CellBold',S), P('離九宮（午年生，火）','CellText',S)],
    [P('大運','CellBold',S), P('己丑（30-39歲）｜ 2026流年：丙午','CellText',S)],
]
info_t = Table(info_data, colWidths=[70, 410])
info_t.setStyle(TableStyle([
    ('FONTNAME',(0,0),(-1,-1),'CN'),
    ('BACKGROUND',(0,0),(0,-1), C['bg_blue']),
    ('GRID',(0,0),(-1,-1), 0.5, C['border']),
    ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
    ('LEFTPADDING',(0,0),(-1,-1),8), ('RIGHTPADDING',(0,0),(-1,-1),8),
    ('TOPPADDING',(0,0),(-1,-1),6), ('BOTTOMPADDING',(0,0),(-1,-1),6),
]))
el.append(info_t)
el.append(Spacer(1, 10*mm))
el.append(Paragraph('報告生成日期：2026年3月28日', S['Small']))
el.append(PageBreak())

# ==================== 一、運勢總覽 ====================
el.append(Paragraph('一、本月運勢總覽', S['H1']))

# 儀表板 — 用自訂列寬
dash_headers = ['項目', '評級', '八字依據', '紫微依據', '綜合建議']
dash_rows = [
    ['財運', '★★★★☆\n佳', '壬辰月＝食神月\n食神生財，利正財', '福德武曲+貪狼廟\n財星旺', '正財不錯，食神生財。\n投資需穩健。'],
    ['事業', '★★★★☆\n佳', '食神制殺\n七殺壓力被化解', '天機化權入事業宮\n有主導權', '工作順暢，\n利主導項目。'],
    ['人際', '★★★★★\n優', '食神主人緣\n口才好、有魅力', '天梁化祿+左輔化科\n雙貴人格局', '本月最大優勢！\n多社交結識貴人。'],
    ['健康', '★★★★☆\n佳', '食神洩秀得宜\n身心舒暢', '疾厄宮本月平靜\n無大礙', '健康良好，\n適合運動養生。'],
    ['感情', '★★★☆☆\n需注意', '辰戌沖\n有波動', '廉貞化忌入夫妻宮\n感情帶刺', '需多溝通，\n少爭執多讚美。'],
]
smart_table(el, dash_headers, dash_rows,
    col_widths=[45, 55, 110, 110, 100],  # 自訂！不再等寬
    styles=S)

# 關鍵詞框
info_box(el, '本月三大關鍵詞', [
    '<b>食神生財</b> — 壬辰月壬水為庚金食神，通過才華和能力賺取正財收入',
    '<b>雙貴人格局</b> — 紫微天梁化祿+左輔化科，難得的雙重貴人加持',
    '<b>月時同吉</b> — 奇門月盤生門旺態在西北方，時盤多次與月盤同吉，能量疊加',
], C['bg_gold'], C['gold'], C['gold'], S)
el.append(PageBreak())

# ==================== 二、八字流月分析 ====================
el.append(Paragraph('二、八字流月深度分析', S['H1']))

# 八字標籤
tag = Table([[Paragraph('八字分析', ParagraphStyle(name='_tag', fontName='CN', fontSize=9, textColor=colors.white))]], colWidths=[65])
tag.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),C['blue']),('ALIGN',(0,0),(-1,-1),'CENTER'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
el.append(tag)
el.append(Spacer(1, 3*mm))

# 四柱表
el.append(Paragraph('命盤四柱', S['H3']))
bazi_headers = ['', '年柱', '月柱', '日柱', '時柱']
bazi_rows = [
    ['天干', '庚（比肩）', '丙（七殺）', '庚（日主）', '丙（七殺）'],
    ['地支', '午（正官）', '戌（偏印）', '戌（偏印）', '戌（偏印）'],
]
smart_table(el, bazi_headers, bazi_rows,
    col_widths=[50, 100, 100, 100, 100],
    header_color=C['blue'], styles=S)

el.append(Paragraph('日主庚金，陽金如刀劍，性剛毅果決。命局七殺三透（丙火），偏印三見（戌土），形成「殺印相生」貴格。日主偏強，需食傷（水）洩秀、財星（木）耗身來平衡。', S['Body']))

el.append(Paragraph('本月流月：壬辰（農曆三月）', S['H2']))

info_box(el, '壬辰月 = 食神月', [
    '壬水 = 庚金的<b>食神</b>（我生者同性）',
    '',
    '<b>食神月的核心含義：</b>',
    '• 食神代表才華表達、口才、人緣、創造力',
    '• 食神生財：食神 → 生財星，通過展現能力獲取收入',
    '• 食神制殺：命局七殺重，食神制殺，本月壓力大幅減輕',
    '',
    '<b>辰土的作用：</b>',
    '• 辰戌沖動印庫，利學習進修、接收新知',
    '• 辰為水庫，壬水歸庫，月初食神力量最強，宜積極行動',
], C['bg_blue'], C['blue'], C['blue'], S)

# 全年走勢
el.append(Paragraph('2026全年流月走勢', S['H2']))
yr_headers = ['月份', '干支', '十神', '運勢', '說明']
yr_rows = [
    ['正月', '庚寅', '比肩', '★★★', '競爭月，同行較多'],
    ['二月', '辛卯', '劫財', '★★', '破財風險，守為上'],
    ['三月', '壬辰', '食神', '★★★★', '← 當月！食神生財'],
    ['四月', '癸巳', '傷官', '★★★', '創意佳但易衝動'],
    ['五月', '甲午', '偏財', '★★★★★', '偏財透出，投資最佳月'],
    ['六月', '乙未', '正財', '★★★★', '正財穩定，薪資獎金利'],
]
smart_table(el, yr_headers, yr_rows,
    col_widths=[50, 50, 50, 60, 270],
    header_color=C['blue'], styles=S, highlight_rows=[2])
el.append(PageBreak())

# ==================== 三、紫微流月 ====================
el.append(Paragraph('三、紫微斗數流月分析', S['H1']))

tag2 = Table([[Paragraph('紫微分析', ParagraphStyle(name='_tag2', fontName='CN', fontSize=9, textColor=colors.white))]], colWidths=[65])
tag2.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),C['purple']),('ALIGN',(0,0),(-1,-1),'CENTER'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
el.append(tag2)
el.append(Spacer(1, 3*mm))

el.append(Paragraph('命盤關鍵宮位', S['H3']))
zw_headers = ['宮位', '主星', '亮度', '解讀']
zw_rows = [
    ['命宮（亥）', '天府', '得地', '財庫星坐命，天生守財格。個性穩重務實'],
    ['財帛宮（未）', '（無主星）', '—', '借對宮紫微力量，財運需主動爭取'],
    ['福德宮（丑）', '武曲+貪狼', '廟', '財星+慾望星雙廟旺，對財富追求強烈'],
    ['遷移宮（巳）', '紫微+七殺', '旺/平', '紫微帝星旺於遷移，出門運極強'],
    ['疾厄宮（午）', '（無主星）', '—', '本月平靜，無大健康隱憂'],
    ['父母宮（子）', '天同+太陰', '旺/廟', '長輩/上司緣好，利提拔'],
]
smart_table(el, zw_headers, zw_rows,
    col_widths=[80, 80, 45, 275],
    header_color=C['purple'], styles=S)

el.append(Paragraph('2026丙午年 四化飛布', S['H2']))
info_box(el, '丙年四化', [
    '<b>化祿：天同</b> → 落父母宮 — 長輩/上司好感度增加，利升遷提拔',
    '<b>化權：天機</b> → 落事業宮 — 事業有主導權，策劃能力強',
    '<b>化科：文昌</b> → 落子女宮 — 利考試、文書、學習',
    '<b>化忌：廉貞</b> → 落夫妻宮 — 感情需多經營，少爭執',
], C['bg_purple'], C['purple'], C['purple'], S)

el.append(Paragraph('農曆三月（壬月）四化', S['H2']))
info_box(el, '壬月四化', [
    '<b>化祿：天梁</b> — 蔭星化祿，有貴人庇護、逢凶化吉',
    '<b>化權：紫微</b> — 帝星得權，氣勢強、決策力好',
    '<b>化科：左輔</b> — 貴人星化科，有人從旁協助',
    '<b>化忌：武曲</b> — 財星化忌，投資理財需謹慎',
    '',
    '重點：天梁化祿 + 左輔化科 = <b>雙貴人格局</b>，難得！但武曲化忌提醒財務操作要保守。',
], C['bg_purple'], C['purple'], C['purple'], S)
el.append(PageBreak())

# ==================== 四、交叉驗證 ====================
el.append(Paragraph('四、八字 × 紫微 交叉驗證', S['H1']))

cross_headers = ['方面', '八字判斷', '紫微判斷', '交叉結論', '信心度']
cross_rows = [
    ['財運', '食神生財\n利正財收入', '武曲化忌\n投資需慎', '正財佳、偏財慎\n工作收入好', '★★★★'],
    ['事業', '食神制殺\n壓力減輕', '天機化權\n入事業宮', '事業有進展\n利主導項目', '★★★★★'],
    ['人際', '食神主人緣\n口才好', '天梁化祿\n左輔化科', '雙貴人格局！\n多社交', '★★★★★'],
    ['健康', '食神洩秀\n身心好', '疾厄宮\n平靜', '健康良好\n利運動養生', '★★★★'],
    ['感情', '辰戌沖\n有波動', '廉貞化忌\n入夫妻宮', '雙重警示\n需多溝通', '★★★'],
]
smart_table(el, cross_headers, cross_rows,
    col_widths=[45, 95, 95, 95, 55],
    styles=S)

info_box(el, '本月綜合建議', [
    '<b>該做的：</b>',
    '• 積極社交、拓展人脈 — 食神+雙貴人，三重加持',
    '• 把握正財收入 — 食神生財，工作收入有望增加',
    '• 學習進修 — 文昌化科+辰戌沖印庫，利考證',
    '• 每週出門沐吉氣 2-3 次 — 遷移宮紫微旺，出門運極強',
    '',
    '<b>不該做的：</b>',
    '• 不宜大額投資或投機 — 武曲化忌',
    '• 不宜與伴侶起衝突 — 廉貞化忌入夫妻宮',
    '• 不宜過度消費 — 辰月土重，守住成果',
], C['bg_gold'], C['gold'], C['gold'], S)
el.append(PageBreak())

# ==================== 五、奇門出門訣 ====================
el.append(Paragraph('五、奇門遁甲出門訣改運方案', S['H1']))

tag3 = Table([[Paragraph('奇門遁甲', ParagraphStyle(name='_tag3', fontName='CN', fontSize=9, textColor=colors.white))]], colWidths=[65])
tag3.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),C['green']),('ALIGN',(0,0),(-1,-1),'CENTER'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
el.append(tag3)
el.append(Spacer(1, 3*mm))

el.append(Paragraph('月盤：壬辰月 陰6局 ｜ 最佳方位：乾六宮（西北 315°）生門旺態 85分', S['Body']))
el.append(Paragraph('出發方向：從啟德往西北方 ≈ 九龍城/黃大仙方向', S['Body']))
el.append(Spacer(1, 3*mm))

el.append(Paragraph('Top 5 黃金吉時', S['H2']))

# 關鍵修正：列寬按內容分配！
top5_headers = ['排名', '日期', '時間', '方位', '分數', '盤面組合', '補運類型']
top5_rows = [
    ['1', '5/7（四）', '21:00', '西北', '150', '生門+天任+六合\n+丁奇+玉女守門+驛馬', '正財/人脈'],
    ['2', '5/1（五）', '23:00', '西北', '135', '生門+天任+九天\n+乙奇+神遁格', '財運突破'],
    ['3', '4/17（五）', '21:00', '西北', '125', '生門+天任天禽\n+值符+驛馬', '貴人送財'],
    ['4', '5/11（一）', '23:00', '西北', '125', '生門+天任天禽\n+值符+驛馬', '貴人送財'],
    ['5', '5/4（一）', '23:00', '西北', '105', '開門+天心+太陰\n+丁奇+玉女守門', '工作運'],
]
smart_table(el, top5_headers, top5_rows,
    col_widths=[32, 58, 38, 38, 35, 185, 70],  # 組合欄給足空間！
    header_color=C['green'], styles=S, highlight_rows=[0, 1, 2])

# 每個吉時的三合一建議
el.append(Paragraph('Top 1 三合一改運策略：5/7（四）21:00', S['H2']))
info_box(el, '全月最強時辰 — 150分', [
    '<b>奇門：</b>生門+天任+六合+丁奇+玉女守門+驛馬+月時同吉',
    '<b>八字：</b>食神月人緣高峰，口才魅力最強的一天',
    '<b>紫微：</b>天梁化祿（貴人庇護）+ 左輔化科（有人協助）',
    '',
    '→ 建議：21:00 出門往西北方，停留40分鐘。',
    '　沐吉氣後安排重要社交或商業洽談，效果最佳。',
], C['bg_green'], C['green'], C['green'], S)

el.append(Paragraph('出門訣標準流程', S['H3']))
for step in [
    '1. 在指定吉時從住家出發',
    '2. 朝<b>西北方</b>前行（九龍城/黃大仙方向）',
    '3. 到達後<b>停留靜心 40 分鐘</b>，充分吸收吉氣',
    '4. 40 分鐘後可自由活動或返家',
]:
    el.append(Paragraph(step, S['BulletItem']))
el.append(PageBreak())

# ==================== 六、按需求分類 ====================
el.append(Paragraph('六、按需求分類改運建議', S['H1']))

for title, color, bg, lines in [
    ('正財運策略', C['gold'], C['bg_gold'], [
        '<b>八字：</b>食神月利正財，工作收入有望增加',
        '<b>紫微：</b>福德武曲+貪狼廟旺，內心求財動力強。但武曲化忌提醒穩健',
        '<b>奇門首選：</b>5/7（四）21:00 西北 150分（生門+六合+玉女守門）',
        '<b>行動：</b>積極爭取工作表現，利升職加薪',
    ]),
    ('工作運策略', C['blue'], C['bg_blue'], [
        '<b>八字：</b>食神制殺，七殺壓力被化解，工作順暢',
        '<b>紫微：</b>天機化權入事業宮，有主導權',
        '<b>奇門首選：</b>5/4（一）23:00 西北 105分（開門+天心+太陰+玉女守門）',
        '<b>行動：</b>大膽提出方案，本月領導力強',
    ]),
    ('貴人運策略', C['purple'], C['bg_purple'], [
        '<b>八字：</b>食神主人緣，說話得體有魅力',
        '<b>紫微：</b>天梁化祿+左輔化科 = 雙貴人格局！',
        '<b>奇門首選：</b>4/17（五）21:00 西北 125分（值符=大貴人送財）',
        '<b>行動：</b>本月是拓展人脈的黃金期，多參加社交活動',
    ]),
]:
    info_box(el, title, lines, bg, color, color, S)

el.append(PageBreak())

# ==================== 七、每週行動 ====================
el.append(Paragraph('七、每週出門訣行動計劃', S['H1']))

weeks = [
    ('第一週 4/17-4/23　開局定調', [
        ['4/17（五）', '21:00', '西北', '★★★★★', '農曆三月第一天，必出門！'],
        ['4/19（日）', '21:00', '西北', '★★★', '週日補運'],
        ['4/22（三）', '21:00', '西南', '★★★★', '開門+天心，工作運'],
    ]),
    ('第二週 4/24-4/30　穩定蓄力', [
        ['4/27（一）', '21:00', '西南', '★★★', '開門+天心'],
        ['4/30（四）', '21:00', '北', '★★★', '生門+天任'],
    ]),
    ('第三週 5/1-5/7　全月高峰！', [
        ['5/1（五）', '23:00', '西北', '★★★★★', '神遁格！財運突破'],
        ['5/2（六）', '21:00', '西北', '★★★★', '生門+玄武'],
        ['5/4（一）', '23:00', '西北', '★★★★', '工作運最佳'],
        ['5/7（四）', '21:00', '西北', '★★★★★', '全月最強 150分！'],
    ]),
    ('第四週 5/8-5/16　收尾鞏固', [
        ['5/11（一）', '23:00', '西北', '★★★★★', '大貴人送財'],
        ['5/12（二）', '21:00', '西北', '★★★★', '生門+九地'],
        ['5/16（六）', '23:00', '西北', '★★★★', '最後機會'],
    ]),
]

for week_title, rows in weeks:
    el.append(Paragraph(week_title, S['H3']))
    smart_table(el, ['日期', '出門', '方位', '推薦', '備註'], rows,
        col_widths=[65, 40, 45, 60, 270],
        styles=S, highlight_rows=[i for i, r in enumerate(rows) if '★★★★★' in r[3]])

el.append(PageBreak())

# ==================== 八、重要提醒 ====================
el.append(Paragraph('八、重要提醒', S['H1']))

reminders = [
    '<b>5/7（四）21:00 必出門</b> — 全月最強，三合一能量巔峰',
    '本月是<b>食神生財月</b>，正財運佳。但紫微武曲化忌提醒<b>投資要穩健</b>',
    '<b>雙貴人格局</b>（天梁化祿+左輔化科）難得，多社交、多結識新朋友',
    '西北方是本月主力方位，從啟德出發約九龍城/黃大仙方向',
    '出門時間是「出發時間」，在指定時辰開始時出門最佳',
    '每週至少出門沐吉氣 <b>2-3 次</b>，持續累積效果最佳',
    '感情方面需注意：廉貞化忌入夫妻宮，<b>多溝通、少爭執</b>',
    '下月（癸巳月＝傷官月）壓力會增加，建議本月多儲備能量',
]
for i, r in enumerate(reminders, 1):
    el.append(Paragraph(f'{i}. {r}', S['Body']))

el.append(Spacer(1, 5*mm))

# 下月預告
info_box(el, '下月預告：農曆四月（癸巳月）= 傷官月', [
    '傷官生財繼續利好，但傷官見官注意職場人際',
    '巳火為庚金長生位，身體能量充沛',
    '建議本月多儲備人脈和能量，為傷官月做準備',
], C['bg'], C['border'], C['text'], S)

el.append(Spacer(1, 10*mm))

# 底部
footer = Table([[Paragraph(
    '本報告結合八字四柱推命、紫微斗數、奇門遁甲三大命理系統交叉分析。<br/>'
    '聲明：本分析僅為基於傳統命理理論的參考建議，不構成任何投資或財務建議。<br/>'
    '報告生成時間：2026-03-28',
    S['Small']
)]], colWidths=[W])
footer.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,-1), C['bg']),
    ('ALIGN',(0,0),(-1,-1),'CENTER'),
    ('TOPPADDING',(0,0),(-1,-1),10), ('BOTTOMPADDING',(0,0),(-1,-1),10),
]))
el.append(footer)

doc.build(el)
print(f"PDF 已生成：{output}")
