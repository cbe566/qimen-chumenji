#!/usr/bin/env python3
"""生成李禹樂 農曆三月 出門訣 PDF 報告"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Chinese', '/Library/Fonts/Arial Unicode.ttf'))

output_path = '/Users/jamie/Desktop/Claude-奇門遁甲出門訣/qimen-dunjia/cases/2026/李禹樂_出門訣沐吉氣方案_農曆三月.pdf'
doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=15*mm, bottomMargin=15*mm, leftMargin=14*mm, rightMargin=14*mm)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='CnTitle', fontName='Chinese', fontSize=20, leading=28, alignment=1, spaceAfter=4*mm))
styles.add(ParagraphStyle(name='CnSub', fontName='Chinese', fontSize=11, leading=16, alignment=1, spaceAfter=6*mm, textColor=colors.HexColor('#555555')))
styles.add(ParagraphStyle(name='CnH1', fontName='Chinese', fontSize=15, leading=22, spaceAfter=3*mm, spaceBefore=6*mm, textColor=colors.HexColor('#1a5276')))
styles.add(ParagraphStyle(name='CnH2', fontName='Chinese', fontSize=12, leading=18, spaceAfter=2*mm, spaceBefore=4*mm, textColor=colors.HexColor('#2c3e50')))
styles.add(ParagraphStyle(name='CnBody', fontName='Chinese', fontSize=9, leading=14, spaceAfter=2*mm))
styles.add(ParagraphStyle(name='CnBodyBold', fontName='Chinese', fontSize=9, leading=14, spaceAfter=2*mm, textColor=colors.HexColor('#c0392b')))
styles.add(ParagraphStyle(name='CnSmall', fontName='Chinese', fontSize=8, leading=12, textColor=colors.grey))
styles.add(ParagraphStyle(name='CnGold', fontName='Chinese', fontSize=10, leading=15, textColor=colors.HexColor('#b7950b'), spaceAfter=2*mm))

el = []

# === 封面 ===
el.append(Spacer(1, 30*mm))
el.append(Paragraph('李禹樂 出門訣沐吉氣方案', styles['CnTitle']))
el.append(Paragraph('農曆三月（2026年4月17日～5月16日）', styles['CnSub']))
el.append(Paragraph('投資補運 ＋ 身體健康 ＋ 家運興旺', styles['CnSub']))
el.append(Spacer(1, 10*mm))

info_data = [
    ['對象', '李禹樂（國曆1986年12月11日申時，丙寅年）'],
    ['住址', '台中市北區文昌東一街115號9樓之10'],
    ['需求', '投資補運、身體健康、家運興旺'],
    ['時間範圍', '2026年4月17日 至 5月16日（農曆三月）'],
    ['分析方法', '月家奇門＋時家奇門雙盤層疊分析'],
    ['掃描盤面', '240個盤面（30天 × 8時辰）'],
    ['可出門時段', '平日19:00-23:00 / 假日07:00-23:00'],
    ['年命宮', '艮八宮（寅年生，土）'],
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
el.append(Paragraph('出門訣沐吉氣的標準流程：', styles['CnBody']))
steps = [
    '1. 在指定的吉時，從住家（台中市北區文昌東一街115號9樓之10）出發',
    '2. 往指定的吉利方位走（不限距離，走出去即可）',
    '3. 到達目的地後停留40分鐘，靜心沐浴吉氣',
    '4. 40分鐘後，回家或前往其他目的地',
]
for s in steps:
    el.append(Paragraph(s, styles['CnBody']))
el.append(Spacer(1, 2*mm))
el.append(Paragraph('核心原理：生門（財門）所在宮位是財氣最旺的方位，開門（事業門）利於工作運，休門（貴人門）利於人際與家庭和諧。本月您的三大需求分別對應不同的門與用神組合，我們已為您從240個盤面中精選出最佳時機。', styles['CnBody']))
el.append(Spacer(1, 4*mm))

# === 月盤分析 ===
el.append(Paragraph('二、月盤方位分析', styles['CnH1']))
el.append(Paragraph('壬辰月（農曆三月）月盤總覽', styles['CnH2']))
el.append(Paragraph('局數：陰6局 ｜ 月令：辰月（土令）｜ 旬空：坤二、離九', styles['CnBody']))

mp_data = [
    ['排名', '宮位', '方位', '門', '星', '神', '旺衰', '分數'],
    ['第1名', '乾六宮', '西北（315°）', '生門', '天任', '白虎', '旺', '85分'],
    ['第2名', '兌七宮', '西（270°）', '休門', '天蓬', '玄武', '囚', '50分'],
]
mp_t = Table(mp_data, colWidths=[42, 52, 72, 40, 40, 40, 35, 42])
mp_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1a5276')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#2c3e50')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#eaf2f8')]),
    ('LEFTPADDING', (0,0), (-1,-1), 4), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
]))
el.append(mp_t)
el.append(Spacer(1, 3*mm))
el.append(Paragraph('結論：本月西北方（乾六宮）生門處於旺態，為絕對主力方位。月盤生門旺態 + 時盤同宮形成「月時同吉」能量疊加，效果最強。', styles['CnBody']))
el.append(PageBreak())

# === Top 5 黃金吉時 ===
el.append(Paragraph('三、Top 5 黃金吉時（必做）', styles['CnH1']))

top5 = [
    {
        'rank': '第1名', 'date': '5月7日（週四）21:00-23:00 亥時', 'score': '160',
        'dir': '西北（315°）', 'palace': '乾六宮',
        'pattern': '生門 + 天任 + 六合 + 丁奇 + 玉女守門 + 驛馬',
        'logic': '全月最強盤面！生門（財門）旺態落乾六宮，天任吉星輔助，六合主合作人脈。天盤丁奇與六合同宮形成「玉女守門」頂級吉格。驛馬臨此宮代表出行動力極強，行動即有財。月時同吉雙重疊加，投資與人脈雙補。',
        'advice': '週四晚上9點從住家出發，往西北方走（約北屯方向）。停留40分鐘沐吉氣。此日適合做投資決策或聯繫重要人脈。',
        'type': '投資/人脈',
    },
    {
        'rank': '第2名', 'date': '5月8日（週五）19:00-21:00 戌時', 'score': '150',
        'dir': '西北（315°）', 'palace': '乾六宮',
        'pattern': '生門 + 天任 + 太陰 + 丁奇 + 玉女守門',
        'logic': '生門旺態 + 太陰（暗中庇護之神）+ 丁奇形成玉女守門。太陰主隱密保護，適合暗中佈局的投資行動。月時同吉加持，財運穩健且受庇護。',
        'advice': '週五下班後7點出門，往西北方走。適合審慎的投資佈局，不宜高調張揚。',
        'type': '投資',
    },
    {
        'rank': '第3名', 'date': '4月17日（週五）21:00-23:00 亥時', 'score': '135',
        'dir': '西北（315°）', 'palace': '乾六宮',
        'pattern': '生門 + 天任天禽 + 值符 + 驛馬',
        'logic': '農曆三月第一天，立即開始補運！生門旺態得值符（八神之首、最大貴人）加持，代表「大貴人送財」。天任天禽雙星同宮，能量加倍。驛馬臨此宮，行動力強。月時同吉。',
        'advice': '農曆三月第一天晚上9點出門，往西北方走。開月首日沐吉氣，為整月財運打下基礎。',
        'type': '投資/貴人',
    },
    {
        'rank': '第4名', 'date': '5月3日（週日）19:00-21:00 戌時', 'score': '120',
        'dir': '西北（315°）', 'palace': '乾六宮',
        'pattern': '生門 + 天任 + 白虎 + 乙奇 + 驛馬',
        'logic': '乙奇為中醫/健康之奇，臨生門同宮，財運與健康雙補。白虎雖為凶神，但與吉門同宮反主果斷行動力。驛馬再臨，適合積極行動。此盤為本月「身體健康」需求的最佳時辰。',
        'advice': '週日傍晚7點出門，往西北方走。可結合散步運動，邊沐吉氣邊鍛鍊身體。',
        'type': '投資/健康',
    },
    {
        'rank': '第5名', 'date': '4月18日（週六）19:00-21:00 戌時', 'score': '115',
        'dir': '西北（315°）', 'palace': '乾六宮',
        'pattern': '生門 + 天任 + 九天',
        'logic': '九天主高遠、突破，臨生門代表財運有向上突破的機會。天任吉星穩定，月時同吉加持。適合有長期投資規劃的行動。',
        'advice': '農曆三月第二天，週六傍晚7點出門。連續兩天沐吉氣，累積財運能量。',
        'type': '投資',
    },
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
    el.append(Paragraph(f"建議：{t['advice']}", styles['CnBody']))
    el.append(Spacer(1, 3*mm))

el.append(PageBreak())

# === 三大需求專題 ===
el.append(Paragraph('四、三大需求專題推薦', styles['CnH1']))

el.append(Paragraph('【投資補運】Top 3', styles['CnH2']))
invest_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '5/7（四）', '21:00', '西北', '生門+天任+六合+丁奇+玉女守門+驛馬', '160'],
    ['2', '5/8（五）', '19:00', '西北', '生門+天任+太陰+丁奇+玉女守門', '150'],
    ['3', '4/17（五）', '21:00', '西北', '生門+天任天禽+值符+驛馬', '135'],
]
inv_t = Table(invest_data, colWidths=[35, 60, 40, 42, 200, 35])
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

el.append(Paragraph('【身體健康】Top 3（天心星/乙奇臨吉門）', styles['CnH2']))
health_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '5/3（日）', '19:00', '西北', '生門+天任+白虎+乙奇（中醫/健康）', '120'],
    ['2', '4/26（日）', '17:00', '西南', '開門+天心天禽+值符（西醫/養生）', '115'],
    ['3', '5/2（六）', '13:00', '南', '開門+天心+六合（健康+人脈）', '115'],
]
hea_t = Table(health_data, colWidths=[35, 60, 40, 42, 200, 35])
hea_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1a8a4a')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#27ae60')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#eafaf1')]),
]))
el.append(hea_t)
el.append(Spacer(1, 4*mm))

el.append(Paragraph('【家運興旺】Top 3（休門+吉神）', styles['CnH2']))
family_data = [
    ['排名', '日期', '時間', '方位', '組合', '分數'],
    ['1', '5/9（六）', '19:00', '西北', '休門+天蓬天禽+值符（貴人護家）', '90'],
    ['2', '5/5（二）', '21:00', '西北', '休門+天蓬+太陰（暗中庇護）', '80'],
    ['3', '4/26（日）', '11:00', '東南', '休門+天蓬+太陰', '30'],
]
fam_t = Table(family_data, colWidths=[35, 60, 40, 42, 200, 35])
fam_t.setStyle(TableStyle([
    ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#6c3483')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
    ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#8e44ad')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f5eef8')]),
]))
el.append(fam_t)
el.append(Spacer(1, 4*mm))

el.append(PageBreak())

# === Top 15 完整排名 ===
el.append(Paragraph('五、Top 15 吉時完整排名', styles['CnH1']))

top15_data = [
    ['名次', '日期', '時間', '方位', '門', '星', '神', '分數', '月時同吉', '補運'],
    ['1', '5/7（四）', '21:00', '西北', '生門', '天任', '六合', '160', '🌟', '投資/人脈'],
    ['2', '5/8（五）', '19:00', '西北', '生門', '天任', '太陰', '150', '🌟', '投資'],
    ['3', '4/17（五）', '21:00', '西北', '生門', '天任天禽', '值符', '135', '🌟', '投資/貴人'],
    ['4', '5/3（日）', '19:00', '西北', '生門', '天任', '白虎', '120', '🌟', '投資/健康'],
    ['5', '4/18（六）', '19:00', '西北', '生門', '天任', '九天', '115', '🌟', '投資'],
    ['6', '4/26（日）', '17:00', '西南', '開門', '天心天禽', '值符', '115', '', '工作/貴人'],
    ['7', '5/2（六）', '13:00', '南', '開門', '天心', '六合', '115', '', '工作/人脈'],
    ['8', '5/3（日）', '17:00', '南', '開門', '天心', '太陰', '115', '', '工作'],
    ['9', '4/19（日）', '17:00', '西北', '生門', '天任', '九地', '110', '🌟', '投資'],
    ['10', '5/2（六）', '21:00', '西北', '生門', '天任', '玄武', '110', '🌟', '投資'],
    ['11', '5/9（六）', '17:00', '西北', '生門', '天任', '騰蛇', '110', '🌟', '投資'],
    ['12', '5/12（二）', '21:00', '西北', '生門', '天任', '九地', '110', '🌟', '投資'],
    ['13', '5/16（六）', '09:00', '東北', '開門', '天心天禽', '值符', '110', '', '工作/貴人'],
    ['14', '4/22（三）', '21:00', '西南', '開門', '天心', '九天', '105', '', '工作'],
    ['15', '5/9（六）', '07:00', '東北', '開門', '天心', '九天', '100', '', '工作'],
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
# 高亮 Top 5
for i in range(1, 6):
    t15_style.append(('BACKGROUND', (0,i), (-1,i), colors.HexColor('#fef9e7')))
t15.setStyle(TableStyle(t15_style))
el.append(t15)
el.append(Spacer(1, 4*mm))

# === 方位規律 ===
el.append(Paragraph('六、方位統計與規律', styles['CnH1']))
dir_data = [
    ['方位', '出現次數', '佔比', '說明'],
    ['西北（乾六宮）', '10次', '67%', '本月主力方位，月盤生門旺態所在'],
    ['南（離九宮）', '2次', '13%', '工作運輔助方位'],
    ['西南（坤二宮）', '2次', '13%', '工作運＋貴人運'],
    ['東北（艮八宮）', '1次', '7%', '工作運（年命宮方位）'],
]
dt = Table(dir_data, colWidths=[95, 55, 40, 220])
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
el.append(Paragraph('從台中北區出發：西北＝大坑/北屯方向（315°），南＝南區/大里方向（180°），西南＝西屯/逢甲方向（225°）', styles['CnBody']))

el.append(PageBreak())

# === 重要提醒 ===
el.append(Paragraph('七、重要提醒', styles['CnH1']))
reminders = [
    '出門時間是「出發時間」：在指定時辰的開始時出門最佳（例如戌時19:00、亥時21:00）。',
    '方位是從住家出發的方向：從台中北區文昌東一街出發，往指定方位走。',
    '停留40分鐘：到達目的地後，靜心停留40分鐘。可以散步、運動、冥想。',
    '投資補運：5/7 和 5/8 是全月投資運最強的兩天，務必把握。',
    '身體健康：5/3 乙奇臨生門，適合結合運動沐吉氣。4/26 天心星臨開門，適合看醫生或做健檢。',
    '家運興旺：5/9 休門+值符，適合與家人一起出門散步沐吉氣。',
    '西北方是本月主財位：日常出門優先選西北方（大坑/北屯方向）。',
    '平日善用晚間時段：下班後19:00-23:00是您的主要出門時間，養成習慣效果最佳。',
    '假日加強補運：假日時間充裕，可以選擇更多時辰沐吉氣，效果累積更強。',
]
for i, r in enumerate(reminders, 1):
    el.append(Paragraph(f"{i}. {r}", styles['CnBody']))

el.append(Spacer(1, 8*mm))
el.append(Paragraph('聲明：本分析僅為基於奇門遁甲理論的參考建議，不構成任何投資或財務建議。', styles['CnSmall']))
el.append(Paragraph('報告生成時間：2026-03-28 ｜ 奇門遁甲分析系統', styles['CnSmall']))

doc.build(el)
print(f"PDF 已生成：{output_path}")
