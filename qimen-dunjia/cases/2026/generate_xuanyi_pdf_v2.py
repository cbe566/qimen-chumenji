#!/usr/bin/env python3
"""生成何宣逸出門訣 PDF 報告"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Chinese', '/Library/Fonts/Arial Unicode.ttf'))

output_path = '/Users/jamie/Desktop/Claude-奇門遁甲出門訣/qimen-dunjia/cases/2026/何宣逸_出門訣沐吉氣方案_202603-04.pdf'
doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=15*mm, bottomMargin=15*mm, leftMargin=14*mm, rightMargin=14*mm)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CnTitle', fontName='Chinese', fontSize=20, leading=28, alignment=1, spaceAfter=4*mm))
styles.add(ParagraphStyle(name='CnSub', fontName='Chinese', fontSize=11, leading=16, alignment=1, spaceAfter=6*mm, textColor=colors.HexColor('#555555')))
styles.add(ParagraphStyle(name='CnH1', fontName='Chinese', fontSize=15, leading=22, spaceAfter=3*mm, spaceBefore=6*mm, textColor=colors.HexColor('#1a5276')))
styles.add(ParagraphStyle(name='CnH2', fontName='Chinese', fontSize=12, leading=18, spaceAfter=2*mm, spaceBefore=4*mm, textColor=colors.HexColor('#2c3e50')))
styles.add(ParagraphStyle(name='CnBody', fontName='Chinese', fontSize=9, leading=14, spaceAfter=2*mm))
styles.add(ParagraphStyle(name='CnBodyBold', fontName='Chinese', fontSize=9, leading=14, spaceAfter=2*mm, textColor=colors.HexColor('#c0392b')))
styles.add(ParagraphStyle(name='CnSmall', fontName='Chinese', fontSize=8, leading=12, textColor=colors.grey))
styles.add(ParagraphStyle(name='CnQuote', fontName='Chinese', fontSize=9, leading=14, leftIndent=10*mm, textColor=colors.HexColor('#2c3e50'), backColor=colors.HexColor('#eaf2f8'), borderPadding=6))
styles.add(ParagraphStyle(name='CnGold', fontName='Chinese', fontSize=10, leading=15, textColor=colors.HexColor('#b7950b'), spaceAfter=2*mm))

el = []

# === 封面 ===
el.append(Spacer(1, 30*mm))
el.append(Paragraph('何宣逸 出門訣沐吉氣方案', styles['CnTitle']))
el.append(Paragraph('偏財運 + 貴人運 + 正財運', styles['CnSub']))
el.append(Spacer(1, 10*mm))

info_data = [
    ['對象', '何宣逸（國曆1990年10月12日戌時）'],
    ['住址', '香港啟德沐寧街8號5座10樓F室'],
    ['需求', '偏財運（六合彩）、貴人運、正財運'],
    ['時間範圍', '2026年3月27日 至 4月30日'],
    ['分析方法', '時家奇門遁甲，共排280個盤面'],
    ['時間限制', '排除上班09-18時（平日）及23-06時（睡覺）'],
    ['用神', '生門（財門）+ 戊（財星）+ 值符（大貴人）'],
]
info_t = Table(info_data, colWidths=[80, 340])
info_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
    ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#eaf2f8')),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#bdc3c7')),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('LEFTPADDING', (0,0), (-1,-1), 6), ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
el.append(info_t)
el.append(Spacer(1, 10*mm))
el.append(Paragraph('報告生成日期：2026年3月27日', styles['CnSmall']))
el.append(PageBreak())

# === 流程說明 ===
el.append(Paragraph('一、出門訣流程說明', styles['CnH1']))
el.append(Paragraph('出門訣沐吉氣的標準流程：', styles['CnBody']))
steps = ['1. 在指定的吉時，從住家（啟德沐寧街8號）出發',
         '2. 往指定的吉利方位走（不限距離，走出去即可）',
         '3. 到達目的地後停留40分鐘，靜心沐浴吉氣',
         '4. 40分鐘後，回家或前往辦事地點']
for s in steps:
    el.append(Paragraph(s, styles['CnBody']))
el.append(Spacer(1, 2*mm))
el.append(Paragraph('核心原理：生門（財門）所在的宮位，就是該時辰財氣最旺的方位。你的需求以偏財為主，因此除了生門，還要特別留意值符（大貴人送財）和天禽星（意外橫財）同宮的盤面——這種組合最利於六合彩等偏財運。', styles['CnBody']))
el.append(Paragraph('六合彩開獎日：每週二、四、六晚上約21:30開獎。建議在開獎當天的吉時出門沐吉氣，然後在回程順路購買彩票。', styles['CnBodyBold']))
el.append(Spacer(1, 4*mm))

# === 月盤方位總覽 ===
el.append(Paragraph('二、月盤方位總覽', styles['CnH1']))

el.append(Paragraph('3月月盤（辛卯月，3/27-4/4）', styles['CnH2']))
el.append(Paragraph('上元陰7局', styles['CnBody']))
el.append(Paragraph('最佳方位：45°（艮八宮）— 開門+天衝(吉)+六合(吉)+戊+丁奇，五項全吉', styles['CnBody']))
el.append(Paragraph('次選：無其他三吉門可用', styles['CnBody']))
el.append(Spacer(1, 2*mm))

el.append(Paragraph('4月月盤（壬辰月，4/5-4/30）', styles['CnH2']))
el.append(Paragraph('甲辰下元陰遁四局', styles['CnBody']))
el.append(Paragraph('第1名：270°（兌七宮）— 100分 — 生門+天心+九地+丙丁星奇朱雀', styles['CnBody']))
el.append(Paragraph('第2名：180°（離九宮）— 75分 — 開門+值符', styles['CnBody']))
el.append(Paragraph('第3名：225°（坤二宮）— 75分 — 休門+九天+丁奇', styles['CnBody']))
el.append(Spacer(1, 2*mm))

el.append(Paragraph('月盤+時盤綜合建議', styles['CnH2']))
el.append(Paragraph('3月底（3/27-4/4）：月盤主方位45°，時盤也以45°為主（65%），兩盤高度吻合', styles['CnBody']))
el.append(Paragraph('4月初至月底（4/5-4/30）：月盤主方位轉為270°，但時盤仍以45°為主。建議以月盤270°為首選，時盤45°為輔助', styles['CnBody']))
el.append(Paragraph('六合彩重點日：4/4在月盤轉換前（主45°→180°），4/25在新月盤期間（主270°→45°）', styles['CnBody']))
el.append(Spacer(1, 3*mm))

mp_data = [
    ['時段', '月盤主方位', '月盤評分', '時盤主方位', '綜合建議'],
    ['3/27-4/4', '45°', '全盤最佳', '45°', '雙盤吻合，45°為最強方位'],
    ['4/5-4/30', '270°', '100分', '45°', '月盤270°為主，時盤45°為輔'],
]
mp_t = Table(mp_data, colWidths=[65, 75, 65, 75, 145])
mp_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1a5276')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#2c3e50')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#eaf2f8')]),
    ('LEFTPADDING', (0,0), (-1,-1), 6), ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
el.append(mp_t)
el.append(Spacer(1, 4*mm))

el.append(PageBreak())

# === Top 4 黃金吉時 ===
el.append(Paragraph('三、Top 4 黃金吉時（105分，必做）', styles['CnH1']))

top4 = [
    {
        'rank': '第1名', 'date': '4月4日（週六）09:00-11:00 巳時',
        'dir': '180°', 'palace': '離九宮',
        'pattern': '生門 + 值符（最吉之神）+ 戊（財星）齊聚',
        'score': '105',
        'logic': '生門（財門）與戊（財星）同落離九宮，又得值符（八神之首、最高貴人）加持。離宮屬火，火生土（生門屬土），宮生門為「門得宮生」，財運有源源不斷的支持。值符臨生門代表「大貴人送財」，三者齊聚是求偏財的最佳格局。',
        'advice': '週六上午9點出門，從啟德往180°走（觀塘海濱公園方向）。停留40分鐘。當天是六合彩開獎日，沐吉氣後順路買彩票。',
        'lotto': True,
    },
    {
        'rank': '第2名', 'date': '4月15日（週二）19:00-21:00 戌時',
        'dir': '45°', 'palace': '艮八宮',
        'pattern': '生門 + 六合（合作貴人）+ 月奇丙',
        'score': '105',
        'logic': '生門與六合同宮落艮八宮，是貴人助財的最佳組合。六合主合和、合作，臨生門表示「通過貴人得財」。月奇丙代表希望和突破。艮宮屬土，門宮比和，財運穩固。此盤同時補偏財和貴人運。',
        'advice': '週二晚上7點下班後出門，往45°走（鑽石山荷里活廣場方向）。停留40分鐘。六合彩開獎日，沐吉氣後買彩票。',
        'lotto': True,
    },
    {
        'rank': '第3名', 'date': '4月25日（週六）15:00-17:00 申時',
        'dir': '45°', 'palace': '艮八宮',
        'pattern': '乙+癸「華蓋逢星」+ 值符',
        'score': '105',
        'logic': '華蓋主貴氣，「逢星」表示才華被賞識、意外受重用。值符臨生門，再次出現「大貴人送財」格局。天任星主穩重，表示此次求財是正道、穩妥的。偏財+貴人雙旺。',
        'advice': '週六下午3點出門，往45°走（黃大仙祠方向）。六合彩開獎日，沐吉氣後可在黃大仙投注站買彩票。到黃大仙祠求財特別靈驗。',
        'lotto': True,
    },
    {
        'rank': '第4名', 'date': '3月29日（週日）11:00-13:00 午時',
        'dir': '135°', 'palace': '巽四宮',
        'pattern': '開門 + 值符，事業極佳',
        'score': '95',
        'logic': '開門（事業門）得值符加持，利於事業運和正財運。巽四宮為風位，主流動性和變化，適合做投資決策和理財規劃。對投資經理來說，此盤利於工作上獲得突破性進展。',
        'advice': '本週日上午11點出門，往東180°走（九龍灣MegaBox方向）。停留40分鐘，適合思考投資策略和工作規劃。',
        'lotto': False,
    },
]

for t in top4:
    el.append(Paragraph(f"{t['rank']}：{t['date']}", styles['CnH2']))
    t_data = [
        ['出門方位', t['dir']],
        ['落宮', t['palace']],
        ['盤面格局', t['pattern']],
        ['評分', f"{t['score']}分"],
    ]
    tt = Table(t_data, colWidths=[80, 340])
    tt.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#fef9e7')),
        ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#d4ac0d')),
        ('LEFTPADDING', (0,0), (-1,-1), 6), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    el.append(tt)
    el.append(Spacer(1, 1*mm))
    el.append(Paragraph(f"坐盤邏輯：{t['logic']}", styles['CnBody']))
    el.append(Paragraph(f"建議：{t['advice']}", styles['CnBody']))
    if t['lotto']:
        el.append(Paragraph('六合彩開獎日，建議沐吉氣後購買彩票！', styles['CnBodyBold']))
    el.append(Spacer(1, 3*mm))

el.append(PageBreak())

# === 六合彩專題 ===
el.append(Paragraph('四、六合彩專題：開獎日吉時對照', styles['CnH1']))
el.append(Paragraph('六合彩開獎日為每週二、四、六。以下是開獎日中盤面較佳的出門沐吉氣時段（均已排除上班時間）：', styles['CnBody']))

lotto_data = [
    ['日期', '星期', '吉時', '方位', '盤面格局', '偏財'],
    ['4/1（二）', '二', '19:00戌時', '45°', '生門+天任，穩財', '★★'],
    ['4/3（四）', '四', '19:00戌時', '45°', '生門+六合，貴人財', '★★★'],
    ['4/4（六）', '六', '09:00巳時', '180°', '生門+值符+戊，三合一', '★★★★★'],
    ['4/8（二）', '二', '19:00戌時', '45°', '生門+天心，正財旺', '★★★'],
    ['4/10（四）', '四', '06:30卯時', '45°', '生門+戊+六合', '★★★★'],
    ['4/12（六）', '六', '09:00巳時', '180°', '生門+值符臨離宮', '★★★★'],
    ['4/15（二）', '二', '19:00戌時', '45°', '生門+六合+丙', '★★★★'],
    ['4/17（四）', '四', '06:30卯時', '45°', '生門+值符+戊', '★★★★'],
    ['4/19（六）', '六', '09:00巳時', '45°', '生門+戊+太陰', '★★★★'],
    ['4/22（二）', '二', '19:00戌時', '45°', '生門+六合+天心', '★★★'],
    ['4/24（四）', '四', '19:00戌時', '180°', '生門+九天，財運高飛', '★★★'],
    ['4/25（六）', '六', '15:00申時', '45°', '華蓋逢星+值符', '★★★★★'],
    ['4/29（二）', '二', '19:00戌時', '45°', '生門+戊+六合', '★★★★'],
]

lt = Table(lotto_data, colWidths=[58, 30, 62, 50, 145, 55])
lt_style = [
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#b7950b')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#d4ac0d')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#fef9e7')]),
]
# 高亮五星日
for i, row in enumerate(lotto_data):
    if i > 0 and '★★★★★' in row[-1]:
        lt_style.append(('BACKGROUND', (0,i), (-1,i), colors.HexColor('#fdebd0')))
        lt_style.append(('TEXTCOLOR', (0,i), (-1,i), colors.HexColor('#b7950b')))
lt.setStyle(TableStyle(lt_style))
el.append(lt)
el.append(Spacer(1, 3*mm))
el.append(Paragraph('重點推薦買六合彩日：4/4（六）和 4/25（六），偏財盤面達到頂級（105分），建議當天沐吉氣後購買。', styles['CnBodyBold']))

el.append(Spacer(1, 6*mm))

# === 方位統計 ===
el.append(Paragraph('五、方位統計與規律', styles['CnH1']))
dir_data = [
    ['方位', '出現次數', '佔比', '說明'],
    ['45°（艮八宮）', '13次', '65%', '本月主財位，日常多往此方向'],
    ['180°（離九宮）', '4次', '20%', '偏財最強方位，含兩個105分盤面'],
    ['西180°（坤二宮）', '2次', '10%', '穩定財位'],
    ['東180°（巽四宮）', '1次', '5%', '正財/事業位'],
]
dt = Table(dir_data, colWidths=[100, 55, 40, 210])
dt.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2c3e50')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (1,0), (2,-1), 'CENTER'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.grey),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8f9fa')]),
]))
el.append(dt)
el.append(Spacer(1, 2*mm))
el.append(Paragraph('從啟德出發：45°＝鑽石山/黃大仙方向，180°＝觀塘/油塘方向', styles['CnBody']))

el.append(PageBreak())

# === 每週行事曆 ===
el.append(Paragraph('六、每週出門訣行事曆', styles['CnH1']))

weeks = [
    ('第一週 3/27-4/2', [
        ['3/28（六）', '15:00', '45°', '★★★', '貴人助財'],
        ['3/29（日）', '11:00', '東180°', '★★★', '正財事業'],
        ['3/30（一）', '19:00', '45°', '★★★', '下班後沐吉氣'],
        ['4/1（二）', '19:00', '45°', '★★', '六合彩日'],
        ['4/2（四）', '06:30', '西180°', '★★★', '上班前晨跑'],
    ]),
    ('第二週 4/3-4/9', [
        ['4/3（四）', '19:00', '45°', '★★★', '六合彩日，貴人財'],
        ['4/4（六）', '09:00', '180°', '★★★★★', '頂級偏財！六合彩必買'],
        ['4/5（日）', '09:00', '45°', '★★', '週日補運'],
        ['4/7（二）', '19:00', '180°', '★★★', '六合彩日'],
    ]),
    ('第三週 4/10-4/16', [
        ['4/10（四）', '06:30', '45°', '★★★★', '六合彩日，晨跑'],
        ['4/12（六）', '09:00', '180°', '★★★★', '六合彩日，偏財旺'],
        ['4/15（二）', '19:00', '45°', '★★★★★', '頂級貴人+偏財！六合彩'],
        ['4/16（四）', '19:00', '180°', '★★★', '六合彩日'],
    ]),
    ('第四週 4/17-4/23', [
        ['4/17（四）', '06:30', '45°', '★★★★', '六合彩日，晨跑'],
        ['4/18（六）', '09:00', '45°', '★★★', '青龍和會'],
        ['4/19（六）', '09:00', '45°', '★★★★', '六合彩日'],
        ['4/20（一）', '19:00', '45°', '★★★', '下班後補運'],
        ['4/22（二）', '19:00', '45°', '★★★', '六合彩日'],
    ]),
    ('第五週 4/24-4/30', [
        ['4/24（四）', '19:00', '180°', '★★★', '六合彩日'],
        ['4/25（六）', '15:00', '45°', '★★★★★', '頂級偏財！六合彩必買'],
        ['4/27（一）', '19:00', '45°', '★★★', '太陰庇護'],
        ['4/29（二）', '19:00', '45°', '★★★★', '六合彩日'],
        ['4/30（四）', '19:00', '45°', '★★★', '月底衝刺'],
    ]),
]

for week_title, rows in weeks:
    el.append(Paragraph(week_title, styles['CnH2']))
    w_data = [['日期', '出門時間', '方位', '重要程度', '備註']] + rows
    wt = Table(w_data, colWidths=[65, 52, 55, 60, 170])
    wt_style = [
        ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('ALIGN', (4,1), (4,-1), 'LEFT'),
        ('GRID', (0,0), (-1,-1), 0.3, colors.grey),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8f9fa')]),
    ]
    for i, r in enumerate(rows, 1):
        if '★★★★★' in r[3]:
            wt_style.append(('BACKGROUND', (0,i), (-1,i), colors.HexColor('#fdebd0')))
    wt.setStyle(TableStyle(wt_style))
    el.append(wt)
    el.append(Spacer(1, 3*mm))

el.append(PageBreak())

# === 地點參考 ===
el.append(Paragraph('七、啟德出發方位地點參考', styles['CnH1']))
loc_data = [
    ['方位', '八宮', '推薦地點', '距離'],
    ['45°', '艮八宮', '從住家出發，沿45°方向走', '1-2km'],
    ['180°', '離九宮', '從住家出發，沿180°方向走', '2-3km'],
    ['東180°', '巽四宮', '從住家出發，沿135°方向走', '1-2km'],
    ['西180°', '坤二宮', '從住家出發，沿225°方向走', '3-5km'],
]
loc_t = Table(loc_data, colWidths=[60, 60, 210, 55])
loc_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2c3e50')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (2,1), (2,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.grey),
]))
el.append(loc_t)
el.append(Spacer(1, 3*mm))
el.append(Paragraph('買六合彩地點建議：沐吉氣後在同一方位的投注站購買，不要跑回家附近買。例如往180°沐吉氣，就在觀塘的投注站買。', styles['CnBodyBold']))

el.append(Spacer(1, 6*mm))

# === 重要提醒 ===
el.append(Paragraph('八、重要提醒', styles['CnH1']))
reminders = [
    '出門時間是「出發時間」：在指定時辰的開始時出門最佳（例如巳時09:00、戌時19:00）。',
    '方位是從住家出發的方向：從啟德沐寧街8號出發，往指定方位走。',
    '停留40分鐘：到達目的地後，靜心停留40分鐘。可以散步、冥想、思考投資策略。',
    '三個頂級日子務必把握：4/4、4/15、4/25 是偏財能量最強的日子。',
    '六合彩策略：在開獎日的吉時出門沐吉氣，然後在同方位的投注站購買。不要提前買，當天沐吉氣後再買。',
    '45°是本月主財位：日常出門優先選45°（鑽石山/黃大仙方向）。',
    '平日善用晚間時段：白天上班，平日吉時多在19:00-21:00戌時，下班後可安排出門沐吉氣。',
]
for i, r in enumerate(reminders, 1):
    el.append(Paragraph(f"{i}. {r}", styles['CnBody']))

el.append(Spacer(1, 8*mm))
el.append(Paragraph('聲明：本分析僅為基於奇門遁甲理論的參考建議，不構成任何投注或財務建議。六合彩中獎率極低，請量力而為、理性娛樂。', styles['CnSmall']))
el.append(Paragraph('報告生成時間：2026-03-27 ｜ 奇門遁甲分析系統', styles['CnSmall']))

doc.build(el)
print(f"PDF 已生成：{output_path}")
