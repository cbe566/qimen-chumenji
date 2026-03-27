#!/usr/bin/env python3
"""生成何紀萳 農曆三月 出門訣 PDF 報告"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Chinese', '/Library/Fonts/Arial Unicode.ttf'))

output_path = '/Users/jamie/Desktop/Claude-奇門遁甲出門訣/qimen-dunjia/cases/2026/何紀萳_出門訣沐吉氣方案_農曆三月.pdf'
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
el.append(Paragraph('何紀萳 出門訣沐吉氣方案', styles['CnTitle']))
el.append(Paragraph('農曆三月（2026年4月17日～5月16日）', styles['CnSub']))
el.append(Paragraph('家運興旺 ＋ 老公財運 ＋ 全家健康', styles['CnSub']))
el.append(Spacer(1, 10*mm))

info_data = [
    ['對象', '何紀萳（國曆1994年10月4日辰時，甲戌年）'],
    ['住址', '香港啟德沐寧街8號5座10樓F室'],
    ['需求', '家運興旺、老公會賺錢、全家平安健康'],
    ['時間範圍', '2026年4月17日 至 5月16日（農曆三月）'],
    ['分析方法', '月家奇門＋時家奇門雙盤層疊分析'],
    ['掃描盤面', '60個盤面（30天 × 2時辰）'],
    ['可出門時段', '21:00-01:00（亥時+子時）'],
    ['年命宮', '乾六宮（戌年生，金）— 與月盤吉方同宮！'],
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
el.append(Spacer(1, 6*mm))
el.append(Paragraph('特別優勢：您的年命宮（乾六宮）恰好與本月月盤最佳方位重合，代表吉氣直入本命，沐吉氣效果特別好！', styles['CnBodyBold']))
el.append(Spacer(1, 6*mm))
el.append(Paragraph('報告生成日期：2026年3月28日', styles['CnSmall']))
el.append(PageBreak())

# === 流程 ===
el.append(Paragraph('一、出門訣流程說明', styles['CnH1']))
steps = [
    '1. 在指定的吉時，從住家（香港啟德沐寧街8號5座10樓F室）出發',
    '2. 往指定的吉利方位走（西北方＝九龍城/黃大仙方向）',
    '3. 到達目的地後停留40分鐘，靜心沐浴吉氣',
    '4. 40分鐘後，回家或前往其他目的地',
]
for s in steps:
    el.append(Paragraph(s, styles['CnBody']))
el.append(Spacer(1, 2*mm))
el.append(Paragraph('核心原理：生門（財門）旺態利補財運（老公賺錢），休門（貴人門）利家庭和諧，天心星/乙奇利健康。出門時心念全家平安、財運亨通，吉氣會導向此意圖。', styles['CnBody']))
el.append(PageBreak())

# === Top 5 ===
el.append(Paragraph('二、Top 5 黃金吉時（必做）', styles['CnH1']))

top5 = [
    {'rank': '第1名', 'date': '5月7日（週四）21:00-23:00 亥時', 'score': '170',
     'dir': '西北（315°）', 'palace': '乾六宮',
     'pattern': '生門 + 天任 + 六合 + 丁奇 + 玉女守門 + 驛馬',
     'logic': '全月最強！170分！生門旺態+六合（家庭和諧、合作）+玉女守門頂級吉格。乾六宮=您的年命宮，吉氣直入本命（+15分）。驛馬加持行動力。一次出門同時補財運+家運+人脈。',
     'type': '財運/家運/人脈'},
    {'rank': '第2名', 'date': '5月1日（週五）23:00-01:00 子時', 'score': '155',
     'dir': '西北（315°）', 'palace': '乾六宮',
     'pattern': '生門 + 天任 + 九天 + 乙奇 + 神遁格',
     'logic': '神遁格（乙+生門+九天）是頂級吉格！九天主突破、上升。乙奇主健康，一次出門同時補財運+健康。年命宮加成+月時同吉。',
     'type': '財運/健康'},
    {'rank': '第3名', 'date': '4月17日（週五）21:00-23:00 亥時', 'score': '145',
     'dir': '西北（315°）', 'palace': '乾六宮',
     'pattern': '生門 + 天任天禽 + 值符 + 驛馬',
     'logic': '農曆三月第一天！值符（最大貴人）臨生門，「大貴人送財」。天任天禽雙星加持。開月第一天沐吉氣，為全月奠定基調。',
     'type': '財運/貴人'},
    {'rank': '第4名', 'date': '5月11日（週一）23:00-01:00 子時', 'score': '145',
     'dir': '西北（315°）', 'palace': '乾六宮',
     'pattern': '生門 + 天任天禽 + 值符 + 驛馬',
     'logic': '與第3名組合完全相同，又一個「大貴人送財」格局。月中再次補運，持續累積。',
     'type': '財運/貴人'},
    {'rank': '第5名', 'date': '5月4日（週一）23:00-01:00 子時', 'score': '125',
     'dir': '西北（315°）', 'palace': '乾六宮',
     'pattern': '開門 + 天心 + 太陰 + 丁奇 + 玉女守門',
     'logic': '開門（事業門）+天心（健康/醫療之星）+太陰（暗中庇護）。玉女守門吉格。本月「全家健康」的最佳時辰，天心利養生保健。太陰護佑全家。',
     'type': '健康/工作'},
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

# === 三大需求 ===
el.append(Paragraph('三、三大需求專題推薦', styles['CnH1']))

el.append(Paragraph('【家運興旺】休門+太陰（暗中庇護全家）', styles['CnH2']))
fam_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '5/5（二）', '21:00', '西北', '休門+天蓬+太陰（暗中庇護）', '90'],
    ['2', '5/8（五）', '23:00', '西北', '休門+天蓬+太陰', '90'],
]
fam_t = Table(fam_data, colWidths=[35, 60, 40, 42, 200, 35])
fam_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#6c3483')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#8e44ad')),
]))
el.append(fam_t)
el.append(Spacer(1, 4*mm))

el.append(Paragraph('【老公賺錢】生門旺態 Top 3', styles['CnH2']))
money_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '5/7（四）', '21:00', '西北', '生門+天任+六合+玉女守門+驛馬', '170'],
    ['2', '5/1（五）', '23:00', '西北', '生門+天任+九天+乙奇+神遁格', '155'],
    ['3', '4/17（五）', '21:00', '西北', '生門+天任天禽+值符+驛馬', '145'],
]
mon_t = Table(money_data, colWidths=[35, 60, 40, 42, 200, 35])
mon_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#b7950b')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#d4ac0d')),
]))
el.append(mon_t)
el.append(Spacer(1, 4*mm))

el.append(Paragraph('【全家健康】天心星/乙奇 Top 3', styles['CnH2']))
hp_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '5/1（五）', '23:00', '西北', '生門+天任+九天+乙奇（健康）+神遁', '155'],
    ['2', '5/4（一）', '23:00', '西北', '開門+天心（醫療）+太陰+玉女守門', '125'],
    ['3', '5/2（六）', '21:00', '西北', '生門+天任+玄武+乙奇', '120'],
]
hp_t = Table(hp_data, colWidths=[35, 60, 40, 42, 200, 35])
hp_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1a8a4a')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#27ae60')),
]))
el.append(hp_t)
el.append(PageBreak())

# === 提醒 ===
el.append(Paragraph('四、重要提醒', styles['CnH1']))
reminders = [
    '您的年命宮（乾六）與月盤吉方重合，本月沐吉氣效果特別好，建議每週至少出門2-3次。',
    '5/7（四）21:00 是全月最佳時辰（170分），務必把握！一次補財運+家運+人脈。',
    '5/1（五）23:00 出現罕見的「神遁格」+乙奇（健康），財運+健康雙補。',
    '家運興旺專屬時辰：5/5（二）21:00 和 5/8（五）23:00，休門+太陰暗中庇護全家。',
    '出門時可心念「全家平安健康、老公財運亨通」，吉氣會導向此意圖。',
    '西北方從啟德出發約九龍城/黃大仙方向，可以散步到附近公園停留40分鐘。',
    '所有吉時均為西北方（乾六宮），方向固定，出門非常方便。',
]
for i, r in enumerate(reminders, 1):
    el.append(Paragraph(f"{i}. {r}", styles['CnBody']))

el.append(Spacer(1, 8*mm))
el.append(Paragraph('聲明：本分析僅為基於奇門遁甲理論的參考建議，不構成任何投資或財務建議。', styles['CnSmall']))
el.append(Paragraph('報告生成時間：2026-03-28 ｜ 奇門遁甲分析系統', styles['CnSmall']))

doc.build(el)
print(f"PDF 已生成：{output_path}")
