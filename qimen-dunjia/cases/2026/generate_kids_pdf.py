#!/usr/bin/env python3
"""生成何亮緯+何芊郳 農曆三月 PDF"""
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

base = '/Users/jamie/Desktop/Claude-奇門遁甲出門訣/qimen-dunjia/cases/2026/'

for kid_name, birth, nianming, nianming_bonus, top5_data, health_data, study_data in [
    ('何亮緯',
     '國曆2018年3月13日子時，戊戌年',
     '乾六宮（戌年生，金）— 與月盤吉方同宮！',
     '特別優勢：亮緯的年命宮（乾六宮）與月盤吉方重合，吉氣直入本命，效果特別好！',
     [
         {'rank': '第1名', 'date': '5月8日（五）19:00-21:00 戌時', 'score': '160', 'dir': '西北（315°）',
          'pattern': '生門+天任+太陰+丁奇+玉女守門', 'type': '健康/智慧',
          'logic': '全月最強！生門旺+太陰庇護+玉女守門。丁奇為文昌星，利讀書。年命宮加成，吉氣直入本命。建議傍晚帶亮緯出門散步沐吉氣。'},
         {'rank': '第2名', 'date': '5月4日（一）17:00-19:00 酉時', 'score': '135', 'dir': '西北（315°）',
          'pattern': '生門+天任+六合+乙奇', 'type': '健康/人際',
          'logic': '乙奇（健康之奇）+六合（人際和諧）。利身體健康和同學相處。'},
         {'rank': '第3名', 'date': '5月11日（一）17:00-19:00 酉時', 'score': '135', 'dir': '西北（315°）',
          'pattern': '生門+天任+九天', 'type': '健康/成長',
          'logic': '九天主上升突破，利孩子成長進步。月時同吉+年命加成。'},
         {'rank': '第4名', 'date': '5月1日（五）17:00-19:00 酉時', 'score': '130', 'dir': '西北（315°）',
          'pattern': '生門+天任+九地+乙奇', 'type': '健康',
          'logic': '九地主穩定，乙奇主健康。適合養成穩定的運動習慣。'},
         {'rank': '第5名', 'date': '5月3日（日）19:00-21:00 戌時', 'score': '130', 'dir': '西北（315°）',
          'pattern': '生門+天任+白虎+乙奇', 'type': '健康/活力',
          'logic': '白虎主行動力+乙奇健康。週日傍晚適合帶孩子戶外運動。'},
     ],
     [['1', '5/4（一）', '17:00', '西北', '生門+天任+六合+乙奇（健康）', '135'],
      ['2', '5/1（五）', '17:00', '西北', '生門+天任+九地+乙奇', '130'],
      ['3', '5/3（日）', '19:00', '西北', '生門+天任+白虎+乙奇', '130']],
     [['1', '5/8（五）', '19:00', '西北', '生門+天任+太陰+丁奇（文昌）+玉女守門', '160'],
      ['2', '4/26（日）', '17:00', '西南', '開門+天心天禽+值符（開啟智慧）', '120'],
      ['3', '5/2（六）', '13:00', '南', '開門+天心+六合', '115']],
    ),
    ('何芊郳',
     '國曆2020年4月29日午時，庚子年',
     '坎一宮（子年生，水）',
     '',
     [
         {'rank': '第1名', 'date': '5月8日（五）19:00-21:00 戌時', 'score': '160', 'dir': '西北（315°）',
          'pattern': '生門+天任+太陰+丁奇+玉女守門', 'type': '健康/智慧',
          'logic': '全月最強！太陰庇護小朋友+丁奇文昌星利讀書+玉女守門頂級吉格。月時同吉。'},
         {'rank': '第2名', 'date': '5月4日（一）17:00-19:00 酉時', 'score': '135', 'dir': '西北（315°）',
          'pattern': '生門+天任+六合+乙奇', 'type': '健康/人際',
          'logic': '乙奇健康+六合人際和諧，利身體和同學關係。'},
         {'rank': '第3名', 'date': '5月11日（一）17:00-19:00 酉時', 'score': '135', 'dir': '西北（315°）',
          'pattern': '生門+天任+九天', 'type': '健康/成長',
          'logic': '九天主上升突破，利孩子學習進步。'},
         {'rank': '第4名', 'date': '5月1日（五）17:00-19:00 酉時', 'score': '130', 'dir': '西北（315°）',
          'pattern': '生門+天任+九地+乙奇', 'type': '健康',
          'logic': '九地穩定+乙奇健康，適合培養規律習慣。'},
         {'rank': '第5名', 'date': '5月3日（日）19:00-21:00 戌時', 'score': '130', 'dir': '西北（315°）',
          'pattern': '生門+天任+白虎+乙奇', 'type': '健康/活力',
          'logic': '白虎行動力+乙奇健康，週日帶孩子戶外活動。'},
     ],
     [['1', '5/4（一）', '17:00', '西北', '生門+天任+六合+乙奇（健康）', '135'],
      ['2', '5/1（五）', '17:00', '西北', '生門+天任+九地+乙奇', '130'],
      ['3', '5/3（日）', '19:00', '西北', '生門+天任+白虎+乙奇', '130']],
     [['1', '5/8（五）', '19:00', '西北', '生門+天任+太陰+丁奇（文昌）+玉女守門', '160'],
      ['2', '5/8（五）', '13:00', '東南', '生門+天任+太陰+丁奇', '130'],
      ['3', '5/7（四）', '17:00', '南', '生門+天任+六合+丁奇', '125']],
    ),
]:
    output = base + f'{kid_name}_出門訣沐吉氣方案_農曆三月.pdf'
    doc = SimpleDocTemplate(output, pagesize=A4, topMargin=15*mm, bottomMargin=15*mm, leftMargin=14*mm, rightMargin=14*mm)
    styles = make_styles()
    el = []

    el.append(Spacer(1, 30*mm))
    el.append(Paragraph(f'{kid_name} 出門訣沐吉氣方案', styles['CnTitle']))
    el.append(Paragraph('農曆三月（2026年4月17日～5月16日）', styles['CnSub']))
    el.append(Paragraph('身體健康 ＋ 讀書開智慧', styles['CnSub']))
    el.append(Spacer(1, 10*mm))

    info = [
        ['對象', f'{kid_name}（{birth}）'],
        ['住址', '台中市北區文昌東一街115號9樓之10'],
        ['需求', '身體健康、讀書開智慧'],
        ['時間範圍', '4月17日 至 5月16日（農曆三月）'],
        ['可出門時段', '07:00-21:00（由父母帶出門）'],
        ['年命宮', nianming],
    ]
    it = Table(info, colWidths=[80, 340])
    it.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#eaf2f8')),
        ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#bdc3c7')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 6), ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    el.append(it)
    if nianming_bonus:
        el.append(Spacer(1, 4*mm))
        el.append(Paragraph(nianming_bonus, styles['CnBodyBold']))
    el.append(Spacer(1, 6*mm))
    el.append(Paragraph('報告生成日期：2026年3月28日', styles['CnSmall']))
    el.append(PageBreak())

    # 流程
    el.append(Paragraph('一、出門訣流程（由父母帶領）', styles['CnH1']))
    el.append(Paragraph(f'1. 在指定吉時，帶{kid_name}從住家出發', styles['CnBody']))
    el.append(Paragraph('2. 朝西北方走（約北屯/大坑方向），可去公園或綠地', styles['CnBody']))
    el.append(Paragraph('3. 到達後停留 40 分鐘，讓孩子在戶外玩耍、散步', styles['CnBody']))
    el.append(Paragraph('4. 40 分鐘後返家', styles['CnBody']))
    el.append(Paragraph('小朋友出門沐吉氣不需要特別儀式，自然玩耍即可吸收吉氣。', styles['CnBody']))
    el.append(PageBreak())

    # Top 5
    el.append(Paragraph('二、Top 5 黃金吉時', styles['CnH1']))
    for t in top5_data:
        el.append(Paragraph(f"{t['rank']}：{t['date']}　　{t['score']}分", styles['CnH2']))
        td = [['方位', t['dir']], ['格局', t['pattern']], ['類型', t['type']]]
        tt = Table(td, colWidths=[60, 360])
        tt.setStyle(TableStyle([
            ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 9),
            ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#fef9e7')),
            ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#d4ac0d')),
            ('LEFTPADDING', (0,0), (-1,-1), 6), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ]))
        el.append(tt)
        el.append(Paragraph(f"說明：{t['logic']}", styles['CnBody']))
        el.append(Spacer(1, 2*mm))

    el.append(PageBreak())

    # 需求專題
    el.append(Paragraph('三、需求專題', styles['CnH1']))

    el.append(Paragraph('【身體健康】乙奇/天心臨吉門 Top 3', styles['CnH2']))
    hd = [['排名', '日期', '時間', '方位', '組合', '分數']] + health_data
    ht = Table(hd, colWidths=[35, 60, 40, 42, 200, 35])
    ht.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1a8a4a')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
        ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#27ae60')),
    ]))
    el.append(ht)
    el.append(Spacer(1, 4*mm))

    el.append(Paragraph('【讀書開智慧】丁奇（文昌）/天心/天輔 Top 3', styles['CnH2']))
    sd = [['排名', '日期', '時間', '方位', '組合', '分數']] + study_data
    st = Table(sd, colWidths=[35, 60, 40, 42, 200, 35])
    st.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'Chinese'), ('FONTSIZE', (0,0), (-1,-1), 8),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2980b9')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'), ('ALIGN', (4,1), (4,-1), 'LEFT'),
        ('GRID', (0,0), (-1,-1), 0.3, colors.HexColor('#3498db')),
    ]))
    el.append(st)
    el.append(Spacer(1, 6*mm))

    el.append(Paragraph('四、給爸媽的提醒', styles['CnH1']))
    tips = [
        f'5/8（五）19:00 是{kid_name}全月最佳時辰（160分），建議傍晚帶孩子出門散步。',
        '西北方（北屯/大坑）有很多公園綠地，適合帶小朋友玩耍沐吉氣。',
        '小朋友不需要特別靜心，在戶外自然玩耍即可吸收吉氣。',
        '建議每週至少帶出門1-2次，養成習慣效果累積最好。',
        '健康首選有乙奇的時辰（5/4、5/1、5/3），讀書首選有丁奇的時辰（5/8）。',
        '可以結合親子活動，全家一起出門，大人小孩都能沐吉氣。',
    ]
    for i, t in enumerate(tips, 1):
        el.append(Paragraph(f"{i}. {t}", styles['CnBody']))

    el.append(Spacer(1, 8*mm))
    el.append(Paragraph('聲明：本分析僅為基於奇門遁甲理論的參考建議。', styles['CnSmall']))

    doc.build(el)
    print(f"PDF 已生成：{output}")
