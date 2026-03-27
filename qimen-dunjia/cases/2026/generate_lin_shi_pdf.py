#!/usr/bin/env python3
"""批量生成 林沅霖+施俊光 農曆三月 PDF"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('Chinese', '/Library/Fonts/Arial Unicode.ttf'))

def make_styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='CnTitle', fontName='Chinese', fontSize=20, leading=28, alignment=1, spaceAfter=4*mm))
    styles.add(ParagraphStyle(name='CnSub', fontName='Chinese', fontSize=11, leading=16, alignment=1, spaceAfter=6*mm, textColor=colors.HexColor('#555555')))
    styles.add(ParagraphStyle(name='CnH1', fontName='Chinese', fontSize=15, leading=22, spaceAfter=3*mm, spaceBefore=6*mm, textColor=colors.HexColor('#1a5276')))
    styles.add(ParagraphStyle(name='CnH2', fontName='Chinese', fontSize=12, leading=18, spaceAfter=2*mm, spaceBefore=4*mm, textColor=colors.HexColor('#2c3e50')))
    styles.add(ParagraphStyle(name='CnBody', fontName='Chinese', fontSize=9, leading=14, spaceAfter=2*mm))
    styles.add(ParagraphStyle(name='CnBodyBold', fontName='Chinese', fontSize=9, leading=14, spaceAfter=2*mm, textColor=colors.HexColor('#c0392b')))
    styles.add(ParagraphStyle(name='CnSmall', fontName='Chinese', fontSize=8, leading=12, textColor=colors.grey))
    return styles

def build_pdf(output_path, name, birth_info, address, direction_desc, nianming_desc, nianming_bonus, top5, top15_data, reminders):
    doc = SimpleDocTemplate(output_path, pagesize=A4, topMargin=15*mm, bottomMargin=15*mm, leftMargin=14*mm, rightMargin=14*mm)
    styles = make_styles()
    el = []

    # 封面
    el.append(Spacer(1, 30*mm))
    el.append(Paragraph(f'{name} 出門訣沐吉氣方案', styles['CnTitle']))
    el.append(Paragraph('農曆三月（2026年4月17日～5月16日）', styles['CnSub']))
    el.append(Paragraph('運勢提升 ＋ 貴人運 ＋ 財運', styles['CnSub']))
    el.append(Spacer(1, 10*mm))

    info_data = [
        ['對象', f'{name}（{birth_info}）'],
        ['住址', address],
        ['需求', '運勢提升、貴人運、財運（金融業）'],
        ['時間範圍', '2026年4月17日 至 5月16日（農曆三月）'],
        ['掃描盤面', '60個盤面（30天 × 2時辰）'],
        ['可出門時段', '21:00-01:00（亥時+子時）'],
        ['年命宮', nianming_desc],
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
    if nianming_bonus:
        el.append(Spacer(1, 4*mm))
        el.append(Paragraph(nianming_bonus, styles['CnBodyBold']))
    el.append(Spacer(1, 6*mm))
    el.append(Paragraph('報告生成日期：2026年3月28日', styles['CnSmall']))
    el.append(PageBreak())

    # 流程
    el.append(Paragraph('一、出門訣流程說明', styles['CnH1']))
    steps = [
        f'1. 在指定的吉時，從住家（{address}）出發',
        f'2. 往指定方位走（{direction_desc}）',
        '3. 到達目的地後停留40分鐘，靜心沐浴吉氣',
        '4. 40分鐘後，回家或前往其他目的地',
    ]
    for s in steps:
        el.append(Paragraph(s, styles['CnBody']))
    el.append(Paragraph('月盤最佳方位：乾六宮（西北）— 生門旺態，85分', styles['CnBody']))
    el.append(PageBreak())

    # Top 5
    el.append(Paragraph('二、Top 5 黃金吉時（必做）', styles['CnH1']))
    for t in top5:
        el.append(Paragraph(f"{t['rank']}：{t['date']}　　{t['score']}分", styles['CnH2']))
        t_data = [
            ['出門方位', t['dir']],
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

    # Top 15
    el.append(Paragraph('三、Top 15 吉時完整排名', styles['CnH1']))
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

    # 提醒
    el.append(Spacer(1, 6*mm))
    el.append(Paragraph('四、重要提醒', styles['CnH1']))
    for i, r in enumerate(reminders, 1):
        el.append(Paragraph(f"{i}. {r}", styles['CnBody']))

    el.append(Spacer(1, 8*mm))
    el.append(Paragraph('聲明：本分析僅為基於奇門遁甲理論的參考建議，不構成任何投資或財務建議。', styles['CnSmall']))

    doc.build(el)
    print(f"PDF 已生成：{output_path}")

# === 林沅霖 ===
base = '/Users/jamie/Desktop/Claude-奇門遁甲出門訣/qimen-dunjia/cases/2026/'

lin_top5 = [
    {'rank': '第1名', 'date': '5月7日（四）21:00-23:00 亥時', 'score': '165', 'dir': '西北（315°）',
     'pattern': '生門+天任+六合+丁奇+玉女守門+驛馬', 'type': '財運/貴人/人脈',
     'logic': '全月最強！生門旺態+六合（人脈合作）+玉女守門頂級吉格+驛馬。金融業最需要的人脈+財運一次補齊。'},
    {'rank': '第2名', 'date': '5月1日（五）23:00-01:00 子時', 'score': '150', 'dir': '西北（315°）',
     'pattern': '生門+天任+九天+乙奇+神遁格', 'type': '財運/運勢突破',
     'logic': '神遁格（頂級吉格）+九天主突破上升。適合做重要投資決策或事業突破。'},
    {'rank': '第3名', 'date': '4月17日（五）21:00-23:00 亥時', 'score': '140', 'dir': '西北（315°）',
     'pattern': '生門+天任天禽+值符+驛馬', 'type': '財運/貴人',
     'logic': '農曆三月第一天！值符臨生門「大貴人送財」。開月首日沐吉氣為全月定調。'},
    {'rank': '第4名', 'date': '5月11日（一）23:00-01:00 子時', 'score': '140', 'dir': '西北（315°）',
     'pattern': '生門+天任天禽+值符+驛馬', 'type': '財運/貴人',
     'logic': '又一個「大貴人送財」格局，月中補運持續累積。'},
    {'rank': '第5名', 'date': '5月4日（一）23:00-01:00 子時', 'score': '120', 'dir': '西北（315°）',
     'pattern': '開門+天心+太陰+丁奇+玉女守門', 'type': '工作/運勢',
     'logic': '開門（事業門）+天心+太陰暗中庇護+玉女守門。利事業運和工作表現。'},
]

lin_top15 = [
    ['名次', '日期', '時間', '方位', '門', '星', '神', '分數', '同吉', '補運'],
    ['1', '5/7（四）', '21:00', '西北', '生門', '天任', '六合', '165', '🌟', '財運/人脈'],
    ['2', '5/1（五）', '23:00', '西北', '生門', '天任', '九天', '150', '🌟', '財運'],
    ['3', '4/17（五）', '21:00', '西北', '生門', '天任天禽', '值符', '140', '🌟', '財運/貴人'],
    ['4', '5/11（一）', '23:00', '西北', '生門', '天任天禽', '值符', '140', '🌟', '財運/貴人'],
    ['5', '5/4（一）', '23:00', '西北', '開門', '天心', '太陰', '120', '🌟', '工作'],
    ['6', '5/16（六）', '23:00', '西北', '生門', '天任', '太陰', '120', '🌟', '財運'],
    ['7', '5/2（六）', '21:00', '西北', '生門', '天任', '玄武', '115', '🌟', '財運'],
    ['8', '5/6（三）', '23:00', '西北', '生門', '天任', '玄武', '115', '🌟', '財運'],
    ['9', '5/12（二）', '21:00', '西北', '生門', '天任', '九地', '115', '🌟', '財運'],
    ['10', '4/22（三）', '21:00', '西南', '開門', '天心', '九天', '110', '', '工作'],
    ['11', '4/30（四）', '21:00', '北', '生門', '天任', '九天', '105', '', '財運'],
    ['12', '5/13（三）', '21:00', '西', '開門', '天心', '六合', '105', '', '工作/人脈'],
    ['13', '5/15（五）', '21:00', '西', '開門', '天心天禽', '值符', '105', '', '工作/貴人'],
    ['14', '4/27（一）', '21:00', '西南', '開門', '天心', '九天', '100', '', '工作'],
    ['15', '5/10（日）', '21:00', '西', '開門', '天心', '九地', '100', '', '工作'],
]

build_pdf(base + '林沅霖_出門訣沐吉氣方案_農曆三月.pdf', '林沅霖',
    '國曆1993年5月20日辰時，癸酉年', '香港佐敦茂林街19號3樓B室',
    '西北方約旺角/油麻地方向', '兌七宮（酉年生，金）',
    '', lin_top5, lin_top15,
    ['5/7（四）21:00 全月最強（165分），務必把握！',
     '5/1（五）23:00 出現罕見的「神遁格」，適合重要投資決策。',
     '4/17（五）農曆三月第一天，出門沐吉氣為全月定調。',
     '西北方是本月主力方位，從佐敦出發約旺角/油麻地方向。',
     '金融業特別需要貴人運，值符臨生門的日子（4/17、5/11）優先安排。',
     '建議每週至少出門2-3次，持續累積效果最佳。'])

# === 施俊光 ===
shi_top5 = [
    {'rank': '第1名', 'date': '5月7日（四）21:00-23:00 亥時', 'score': '170', 'dir': '西北（315°）',
     'pattern': '生門+天任+六合+丁奇+玉女守門+驛馬', 'type': '財運/貴人/人脈',
     'logic': '全月最強170分！年命宮=乾六=月盤吉方，吉氣直入本命。生門旺+六合+玉女守門+驛馬，財運人脈全開。'},
    {'rank': '第2名', 'date': '5月1日（五）23:00-01:00 子時', 'score': '155', 'dir': '西北（315°）',
     'pattern': '生門+天任+九天+乙奇+神遁格', 'type': '財運/運勢突破',
     'logic': '神遁格頂級吉格+九天突破。年命宮加成。適合重大投資決策。'},
    {'rank': '第3名', 'date': '4月17日（五）21:00-23:00 亥時', 'score': '145', 'dir': '西北（315°）',
     'pattern': '生門+天任天禽+值符+驛馬', 'type': '財運/貴人',
     'logic': '農曆三月第一天！值符「大貴人送財」+驛馬+年命宮加持。'},
    {'rank': '第4名', 'date': '5月11日（一）23:00-01:00 子時', 'score': '145', 'dir': '西北（315°）',
     'pattern': '生門+天任天禽+值符+驛馬', 'type': '財運/貴人',
     'logic': '又一個「大貴人送財」，月中再次補運。'},
    {'rank': '第5名', 'date': '5月4日（一）23:00-01:00 子時', 'score': '125', 'dir': '西北（315°）',
     'pattern': '開門+天心+太陰+丁奇+玉女守門', 'type': '工作/運勢',
     'logic': '開門事業門+天心+玉女守門。年命宮加成。利工作表現和事業運。'},
]

shi_top15 = [
    ['名次', '日期', '時間', '方位', '門', '星', '神', '分數', '同吉', '補運'],
    ['1', '5/7（四）', '21:00', '西北', '生門', '天任', '六合', '170', '🌟', '財運/人脈'],
    ['2', '5/1（五）', '23:00', '西北', '生門', '天任', '九天', '155', '🌟', '財運'],
    ['3', '4/17（五）', '21:00', '西北', '生門', '天任天禽', '值符', '145', '🌟', '財運/貴人'],
    ['4', '5/11（一）', '23:00', '西北', '生門', '天任天禽', '值符', '145', '🌟', '財運/貴人'],
    ['5', '5/4（一）', '23:00', '西北', '開門', '天心', '太陰', '125', '🌟', '工作'],
    ['6', '5/16（六）', '23:00', '西北', '生門', '天任', '太陰', '125', '🌟', '財運'],
    ['7', '5/2（六）', '21:00', '西北', '生門', '天任', '玄武', '120', '🌟', '財運'],
    ['8', '5/6（三）', '23:00', '西北', '生門', '天任', '玄武', '120', '🌟', '財運'],
    ['9', '5/12（二）', '21:00', '西北', '生門', '天任', '九地', '120', '🌟', '財運'],
    ['10', '4/22（三）', '21:00', '西南', '開門', '天心', '九天', '110', '', '工作'],
    ['11', '4/30（四）', '21:00', '北', '生門', '天任', '九天', '105', '', '財運'],
    ['12', '4/27（一）', '21:00', '西南', '開門', '天心', '九天', '100', '', '工作'],
    ['13', '5/9（六）', '23:00', '西北', '開門', '天心天禽', '值符', '100', '🌟', '工作/貴人'],
    ['14', '5/10（日）', '21:00', '西北', '休門', '天蓬', '九天', '100', '🌟', '貴人'],
    ['15', '5/13（三）', '21:00', '西', '開門', '天心', '六合', '100', '', '工作/人脈'],
]

build_pdf(base + '施俊光_出門訣沐吉氣方案_農曆三月.pdf', '施俊光',
    '國曆1983年8月20日酉時，癸亥年', '香港啟德沐泰街10號2B座38樓G室',
    '西北方約九龍城/黃大仙方向', '乾六宮（亥年生，金）— 與月盤吉方同宮！',
    '特別優勢：您的年命宮（乾六宮）與本月月盤最佳方位重合，吉氣直入本命，沐吉氣效果特別好！',
    shi_top5, shi_top15,
    ['年命宮=乾六=月盤吉方，本月沐吉氣效果特別好，建議每週至少2-3次。',
     '5/7（四）21:00 全月最強（170分），務必把握！',
     '5/1（五）23:00 出現罕見的「神遁格」，適合重大投資決策。',
     '4/17（五）農曆三月第一天，出門沐吉氣為全月定調。',
     '金融業特別需要貴人運，值符臨生門的日子（4/17、5/11）優先安排。',
     '西北方從啟德出發約九龍城/黃大仙方向。',
     '持續累積是關鍵，每週出門2-3次效果最佳。'])
