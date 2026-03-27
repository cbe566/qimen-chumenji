#!/usr/bin/env python3
"""生成何則興 農曆三月 出門訣 PDF 報告"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Chinese', '/Library/Fonts/Arial Unicode.ttf'))

output_path = '/Users/jamie/Desktop/Claude-奇門遁甲出門訣/qimen-dunjia/cases/2026/何則興_出門訣沐吉氣方案_農曆三月.pdf'
doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=15*mm, bottomMargin=15*mm, leftMargin=14*mm, rightMargin=14*mm)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CnTitle', fontName='Chinese', fontSize=20, leading=28, alignment=1, spaceAfter=4*mm))
styles.add(ParagraphStyle(name='CnSub', fontName='Chinese', fontSize=11, leading=16, alignment=1, spaceAfter=6*mm, textColor=colors.HexColor('#555555')))
styles.add(ParagraphStyle(name='CnH1', fontName='Chinese', fontSize=15, leading=22, spaceAfter=3*mm, spaceBefore=6*mm, textColor=colors.HexColor('#1a5276')))
styles.add(ParagraphStyle(name='CnH2', fontName='Chinese', fontSize=12, leading=18, spaceAfter=2*mm, spaceBefore=4*mm, textColor=colors.HexColor('#2c3e50')))
styles.add(ParagraphStyle(name='CnBody', fontName='Chinese', fontSize=9, leading=14, spaceAfter=2*mm))
styles.add(ParagraphStyle(name='CnBodyBold', fontName='Chinese', fontSize=9, leading=14, spaceAfter=2*mm, textColor=colors.HexColor('#c0392b')))
styles.add(ParagraphStyle(name='CnSmall', fontName='Chinese', fontSize=8, leading=12, textColor=colors.grey))

el = []

# === 封面 ===
el.append(Spacer(1, 30*mm))
el.append(Paragraph('何則興 出門訣沐吉氣方案', styles['CnTitle']))
el.append(Paragraph('農曆三月（2026年4月17日～5月16日）', styles['CnSub']))
el.append(Paragraph('開發客戶 ＋ 投資理財 ＋ 賣房', styles['CnSub']))
el.append(Spacer(1, 10*mm))

info_data = [
    ['對象', '何則興（國曆1992年2月16日寅時，壬申年）'],
    ['住址', '台中市北區文昌東一街115號9樓之10'],
    ['需求', '開發客戶（業務拓展）、投資理財、賣掉投資房'],
    ['時間範圍', '2026年4月17日 至 5月16日（農曆三月）'],
    ['分析方法', '月家奇門＋時家奇門雙盤層疊分析'],
    ['掃描盤面', '240個盤面（30天 × 8時辰）'],
    ['可出門時段', '07:00-23:00（排除睡覺時間）'],
    ['年命宮', '坤二宮（申年生，土）'],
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
el.append(Paragraph('報告生成日期：2026年3月28日', styles['CnSmall']))
el.append(PageBreak())

# === 流程說明 ===
el.append(Paragraph('一、出門訣流程說明', styles['CnH1']))
steps = [
    '1. 在指定的吉時，從住家（台中市北區文昌東一街115號9樓之10）出發',
    '2. 往指定的吉利方位走（不限距離，走出去即可）',
    '3. 到達目的地後停留40分鐘，靜心沐浴吉氣',
    '4. 40分鐘後，回家或前往其他目的地',
]
for s in steps:
    el.append(Paragraph(s, styles['CnBody']))
el.append(Spacer(1, 2*mm))
el.append(Paragraph('核心原理：生門（財門）旺態利投資理財與賣房，開門（事業門）利開發客戶與業務拓展。本月您的三大需求分別對應不同的門與用神組合，已從240個盤面中精選最佳時機。', styles['CnBody']))
el.append(Spacer(1, 4*mm))

# === 月盤分析 ===
el.append(Paragraph('二、月盤方位分析', styles['CnH1']))
el.append(Paragraph('壬辰月（農曆三月） 陰6局 ｜ 辰月（土令）｜ 旬空：坤二、離九', styles['CnBody']))
el.append(Paragraph('⚠ 注意：您的年命宮（坤二）本月逢空亡，建議多做出門訣補運。', styles['CnBodyBold']))
el.append(Spacer(1, 2*mm))
el.append(Paragraph('月盤最佳方位：乾六宮（西北，315°）— 生門旺態，85分', styles['CnBody']))
el.append(PageBreak())

# === Top 5 ===
el.append(Paragraph('三、Top 5 黃金吉時（必做）', styles['CnH1']))

top5 = [
    {'rank': '第1名', 'date': '5月7日（週四）21:00-23:00 亥時', 'score': '160',
     'dir': '西北（315°）', 'palace': '乾六宮',
     'pattern': '生門 + 天任 + 六合 + 丁奇 + 玉女守門 + 驛馬',
     'logic': '全月最強盤面！生門旺態+六合（人脈合作）+玉女守門頂級吉格+驛馬加持。投資理財與開發客戶雙管齊下。六合主合作，適合約見重要客戶或談投資合作。',
     'type': '投資/開發客戶'},
    {'rank': '第2名', 'date': '5月8日（週五）19:00-21:00 戌時', 'score': '150',
     'dir': '西北（315°）', 'palace': '乾六宮',
     'pattern': '生門 + 天任 + 太陰 + 丁奇 + 玉女守門',
     'logic': '太陰主暗中庇護，適合低調佈局的投資行動或房產交易。玉女守門吉格加持，財運穩健受庇護。',
     'type': '投資/賣房'},
    {'rank': '第3名', 'date': '5月7日（週四）17:00-19:00 酉時', 'score': '145',
     'dir': '南（180°）', 'palace': '離九宮',
     'pattern': '生門 + 天任 + 六合 + 丁奇 + 玉女守門',
     'logic': '與第1名同天不同時辰，方位轉南方。離九宮火生生門土，宮生門大吉。年命坤二土得離九火生養，吉氣直入本命。六合利開發客戶，建議下班前出門。',
     'type': '投資/開發客戶'},
    {'rank': '第4名', 'date': '5月8日（週五）11:00-13:00 午時', 'score': '145',
     'dir': '南（180°）', 'palace': '離九宮',
     'pattern': '生門 + 天任 + 太陰 + 丁奇 + 玉女守門',
     'logic': '午時出門，離九宮火生年命坤二土（+15分）。太陰暗中庇護，適合進行房產談判或投資決策。',
     'type': '投資/賣房'},
    {'rank': '第5名', 'date': '4月17日（週五）21:00-23:00 亥時', 'score': '135',
     'dir': '西北（315°）', 'palace': '乾六宮',
     'pattern': '生門 + 天任天禽 + 值符 + 驛馬',
     'logic': '農曆三月第一天！值符（八神之首）臨生門，「大貴人送財」格局。天任天禽雙星，驛馬加持。開月首日沐吉氣，為整月定調。',
     'type': '投資/貴人'},
]

for t in top5:
    el.append(Paragraph(f"{t['rank']}：{t['date']}　　{t['score']}分", styles['CnH2']))
    t_data = [
        ['出門方位', t['dir']],
        ['落宮', t['palace']],
        ['盤面格局', t['pattern']],
        ['補運類型', t['type']],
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
    el.append(Spacer(1, 3*mm))

el.append(PageBreak())

# === 三大需求專題 ===
el.append(Paragraph('四、三大需求專題推薦', styles['CnH1']))

el.append(Paragraph('【開發客戶】開門+六合/值符 Top 3', styles['CnH2']))
el.append(Paragraph('開門為事業門，六合主合作人脈，值符主大貴人。業務開發首選這些組合。', styles['CnBody']))
cd_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '4/26（日）', '17:00', '西南', '開門+天心天禽+值符（頂級貴人）', '120'],
    ['2', '5/2（六）', '13:00', '南', '開門+天心+六合（人脈合作）', '115'],
    ['3', '4/21（二）', '17:00', '西南', '開門+天心天禽+值符', '110'],
]
cd_t = Table(cd_data, colWidths=[35, 60, 40, 42, 200, 35])
cd_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2980b9')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#3498db')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#ebf5fb')]),
]))
el.append(cd_t)
el.append(Spacer(1, 4*mm))

el.append(Paragraph('【投資理財】生門旺態 Top 3', styles['CnH2']))
inv_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '5/7（四）', '21:00', '西北', '生門+天任+六合+丁奇+玉女守門+驛馬', '160'],
    ['2', '5/8（五）', '19:00', '西北', '生門+天任+太陰+丁奇+玉女守門', '150'],
    ['3', '5/7（四）', '17:00', '南', '生門+天任+六合+丁奇+玉女守門', '145'],
]
inv_t = Table(inv_data, colWidths=[35, 60, 40, 42, 200, 35])
inv_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#b7950b')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#d4ac0d')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#fef9e7')]),
]))
el.append(inv_t)
el.append(Spacer(1, 4*mm))

el.append(Paragraph('【賣房】生門旺態+太陰（暗中交易順利）', styles['CnH2']))
el.append(Paragraph('賣房屬於財產交易，以生門（財門）為主用神，太陰（暗中庇護）為輔。建議在以下時辰出門沐吉氣，出門時心念「房產順利成交」。', styles['CnBody']))
sell_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '5/8（五）', '19:00', '西北', '生門+天任+太陰+玉女守門（暗中庇護）', '150'],
    ['2', '5/8（五）', '11:00', '南', '生門+天任+太陰+玉女守門', '145'],
    ['3', '5/3（日）', '19:00', '西北', '生門+天任+白虎（果斷行動）', '120'],
]
sell_t = Table(sell_data, colWidths=[35, 60, 40, 42, 200, 35])
sell_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#6c3483')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#8e44ad')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f5eef8')]),
]))
el.append(sell_t)
el.append(PageBreak())

# === Top 15 ===
el.append(Paragraph('五、Top 15 吉時完整排名', styles['CnH1']))
top15_data = [
    ['名次', '日期', '時間', '方位', '門', '星', '神', '分數', '同吉', '補運'],
    ['1', '5/7（四）', '21:00', '西北', '生門', '天任', '六合', '160', '🌟', '投資/人脈'],
    ['2', '5/8（五）', '19:00', '西北', '生門', '天任', '太陰', '150', '🌟', '投資/賣房'],
    ['3', '5/7（四）', '17:00', '南', '生門', '天任', '六合', '145', '', '投資/人脈'],
    ['4', '5/8（五）', '11:00', '南', '生門', '天任', '太陰', '145', '', '投資/賣房'],
    ['5', '4/17（五）', '21:00', '西北', '生門', '天任天禽', '值符', '135', '🌟', '投資/貴人'],
    ['6', '5/4（一）', '17:00', '西北', '生門', '天任', '六合', '125', '🌟', '投資/人脈'],
    ['7', '5/11（一）', '17:00', '西北', '生門', '天任', '九天', '125', '🌟', '投資'],
    ['8', '4/26（日）', '17:00', '西南', '開門', '天心天禽', '值符', '120', '', '開發客戶'],
    ['9', '5/1（五）', '17:00', '西北', '生門', '天任', '九地', '120', '🌟', '投資'],
    ['10', '5/3（日）', '19:00', '西北', '生門', '天任', '白虎', '120', '🌟', '投資/賣房'],
    ['11', '4/18（六）', '19:00', '西北', '生門', '天任', '九天', '115', '🌟', '投資'],
    ['12', '5/2（六）', '13:00', '南', '開門', '天心', '六合', '115', '', '開發客戶'],
    ['13', '5/3（日）', '17:00', '南', '開門', '天心', '太陰', '115', '', '工作'],
    ['14', '5/8（五）', '13:00', '東南', '生門', '天任', '太陰', '115', '', '投資'],
    ['15', '5/14（四）', '07:00', '東北', '開門', '天心', '太陰', '115', '', '工作'],
]
t15 = Table(top15_data, colWidths=[28, 55, 35, 35, 35, 50, 35, 30, 42, 65])
t15_style = [
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 7.5),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1a5276')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#2c3e50')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#eaf2f8')]),
    ('LEFTPADDING', (0,0), (-1,-1), 3), ('RIGHTPADDING', (0,0), (-1,-1), 3),
    ('TOPPADDING', (0,0), (-1,-1), 2), ('BOTTOMPADDING', (0,0), (-1,-1), 2),
]
for i in range(1, 6):
    t15_style.append(('BACKGROUND', (0,i), (-1,i), colors.HexColor('#fef9e7')))
t15.setStyle(TableStyle(t15_style))
el.append(t15)
el.append(Spacer(1, 4*mm))

# === 方位統計 ===
el.append(Paragraph('六、方位統計', styles['CnH1']))
dir_data = [
    ['方位', '出現次數', '佔比', '說明'],
    ['西北（乾六宮）', '9次', '60%', '月盤生門旺態，投資主力方位'],
    ['南（離九宮）', '4次', '27%', '離火生年命坤土，吉氣滋養命主'],
    ['西南（坤二宮）', '2次', '13%', '年命宮方位，開發客戶首選'],
]
dt = Table(dir_data, colWidths=[95, 55, 40, 220])
dt.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2c3e50')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (1,0), (2,-1), 'CENTER'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.grey),
]))
el.append(dt)
el.append(Spacer(1, 2*mm))
el.append(Paragraph('從台中北區出發：西北＝大坑/北屯方向，南＝南區/大里方向，西南＝西屯/逢甲方向', styles['CnBody']))

el.append(PageBreak())

# === 重要提醒 ===
el.append(Paragraph('七、重要提醒', styles['CnH1']))
reminders = [
    '5/7 和 5/8 是全月最強的兩天，務必把握。5/7 下午+晚上可連做兩次（酉時南方+亥時西北）。',
    '開發客戶首選 4/26（日）17:00 西南方，開門+天心+值符，頂級貴人格局。',
    '賣房建議在 5/8 的生門+太陰時辰沐吉氣後，安排房產帶看或談判。太陰主暗中成交。',
    '年命宮（坤二）本月逢空亡，代表自身能量偏弱，更需要靠出門訣沐吉氣來補強。',
    '西北方是本月投資主力方位，日常多往北屯/大坑方向活動。',
    '南方（離九宮）火生年命坤土，吉氣直入本命，是您個人的特殊加分方位。',
    '建議每週至少出門沐吉氣 2-3 次，持續累積效果最佳。',
]
for i, r in enumerate(reminders, 1):
    el.append(Paragraph(f"{i}. {r}", styles['CnBody']))

el.append(Spacer(1, 8*mm))
el.append(Paragraph('聲明：本分析僅為基於奇門遁甲理論的參考建議，不構成任何投資或財務建議。', styles['CnSmall']))
el.append(Paragraph('報告生成時間：2026-03-28 ｜ 奇門遁甲分析系統', styles['CnSmall']))

doc.build(el)
print(f"PDF 已生成：{output_path}")
