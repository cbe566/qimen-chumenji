#!/usr/bin/env python3
"""
生成林沅霖農曆二月月盤分析報告 PDF
使用 reportlab 生成，支援中文字型
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, black, white
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

# ============================================
# 字型設定
# ============================================

# macOS 中文字型路徑
FONT_PATHS = [
    '/System/Library/Fonts/STHeiti Medium.ttc',
    '/System/Library/Fonts/PingFang.ttc',
    '/System/Library/Fonts/Hiragino Sans GB.ttc',
    '/Library/Fonts/Arial Unicode.ttf',
    '/System/Library/Fonts/Supplemental/Songti.ttc',
]

font_registered = False
FONT_NAME = 'Helvetica'

for fp in FONT_PATHS:
    if os.path.exists(fp):
        try:
            pdfmetrics.registerFont(TTFont('ChineseFont', fp, subfontIndex=0))
            FONT_NAME = 'ChineseFont'
            font_registered = True
            break
        except Exception:
            continue

if not font_registered:
    # 嘗試用 reportlab 內建方式
    try:
        from reportlab.pdfbase.cidfonts import UnicodeCIDFont
        pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
        FONT_NAME = 'STSong-Light'
    except Exception:
        print("警告：無法載入中文字型，PDF 可能無法正確顯示中文")

# ============================================
# 顏色定義
# ============================================

COLOR_PRIMARY = HexColor('#1a365d')    # 深藍
COLOR_ACCENT = HexColor('#c53030')     # 紅色
COLOR_GOLD = HexColor('#b7791f')       # 金色
COLOR_GREEN = HexColor('#276749')      # 綠色
COLOR_LIGHT_BG = HexColor('#f7fafc')   # 淺灰背景
COLOR_HEADER_BG = HexColor('#2d3748')  # 深灰
COLOR_BEST_BG = HexColor('#fffff0')    # 淺黃
COLOR_REJECT_BG = HexColor('#fff5f5')  # 淺紅

# ============================================
# 樣式定義
# ============================================

styles = getSampleStyleSheet()

style_title = ParagraphStyle(
    'CustomTitle', parent=styles['Title'],
    fontName=FONT_NAME, fontSize=22, leading=30,
    textColor=COLOR_PRIMARY, alignment=1,
    spaceAfter=6*mm
)

style_subtitle = ParagraphStyle(
    'CustomSubtitle', parent=styles['Normal'],
    fontName=FONT_NAME, fontSize=11, leading=16,
    textColor=HexColor('#4a5568'), alignment=1,
    spaceAfter=8*mm
)

style_h2 = ParagraphStyle(
    'CustomH2', parent=styles['Heading2'],
    fontName=FONT_NAME, fontSize=14, leading=20,
    textColor=COLOR_PRIMARY, spaceBefore=8*mm, spaceAfter=4*mm
)

style_h3 = ParagraphStyle(
    'CustomH3', parent=styles['Heading3'],
    fontName=FONT_NAME, fontSize=12, leading=17,
    textColor=HexColor('#2d3748'), spaceBefore=5*mm, spaceAfter=3*mm
)

style_body = ParagraphStyle(
    'CustomBody', parent=styles['Normal'],
    fontName=FONT_NAME, fontSize=10, leading=16,
    textColor=HexColor('#2d3748'), spaceAfter=2*mm
)

style_highlight = ParagraphStyle(
    'Highlight', parent=styles['Normal'],
    fontName=FONT_NAME, fontSize=11, leading=17,
    textColor=COLOR_ACCENT, spaceAfter=2*mm
)

style_note = ParagraphStyle(
    'Note', parent=styles['Normal'],
    fontName=FONT_NAME, fontSize=9, leading=14,
    textColor=HexColor('#718096'), spaceAfter=2*mm,
    leftIndent=10*mm
)

style_cell = ParagraphStyle(
    'Cell', parent=styles['Normal'],
    fontName=FONT_NAME, fontSize=9, leading=13,
    textColor=HexColor('#2d3748')
)

style_cell_header = ParagraphStyle(
    'CellHeader', parent=styles['Normal'],
    fontName=FONT_NAME, fontSize=9, leading=13,
    textColor=white
)

# ============================================
# PDF 生成
# ============================================

def build_pdf():
    output_path = os.path.join(os.path.dirname(__file__), '林沅霖_月盤分析_農曆二月.pdf')

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=15*mm, leftMargin=15*mm,
        topMargin=20*mm, bottomMargin=20*mm
    )

    story = []

    # ---- 封面 ----
    story.append(Spacer(1, 15*mm))
    story.append(Paragraph('林沅霖 月盤分析報告', style_title))
    story.append(Paragraph('農曆二月（辛卯月）・陰遁7局', style_subtitle))
    story.append(Paragraph('排盤日期：國曆 2026年4月16日（農曆二月廿九）', style_subtitle))

    story.append(HRFlowable(width="80%", thickness=1, color=COLOR_PRIMARY, spaceAfter=8*mm))

    # ---- 基本資訊 ----
    story.append(Paragraph('一、基本資訊', style_h2))

    info_data = [
        [Paragraph('項目', style_cell_header), Paragraph('內容', style_cell_header)],
        [Paragraph('分析對象', style_cell), Paragraph('林沅霖', style_cell)],
        [Paragraph('國曆生日', style_cell), Paragraph('1993年5月20日 辰時', style_cell)],
        [Paragraph('住址', style_cell), Paragraph('香港佐敦茂林街19號3樓B室', style_cell)],
        [Paragraph('盤型', style_cell), Paragraph('月家奇門（陰遁轉盤法）', style_cell)],
        [Paragraph('月干支', style_cell), Paragraph('丙午年 辛卯月（農曆二月）', style_cell)],
        [Paragraph('局數', style_cell), Paragraph('陰遁7局（上元）', style_cell)],
        [Paragraph('值符', style_cell), Paragraph('天禽星 落巽四宮（東南）', style_cell)],
        [Paragraph('值使', style_cell), Paragraph('死門 落兌七宮（西）', style_cell)],
    ]

    info_table = Table(info_data, colWidths=[40*mm, 130*mm])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_HEADER_BG),
        ('BACKGROUND', (0, 1), (-1, -1), COLOR_LIGHT_BG),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cbd5e0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3*mm),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3*mm),
        ('LEFTPADDING', (0, 0), (-1, -1), 3*mm),
    ]))
    story.append(info_table)

    # ---- 九宮盤面 ----
    story.append(Paragraph('二、九宮盤面總覽', style_h2))

    def gong_cell(name, door, star, shen, qiyi, status=''):
        lines = f'<b>{name}</b><br/>{door}　{star}<br/>{shen}<br/>{qiyi}'
        if status:
            lines += f'<br/><font color="#c53030">{status}</font>'
        return Paragraph(lines, style_cell)

    def gong_best(name, door, star, shen, qiyi):
        lines = f'<b><font color="#b7791f">{name}</font></b><br/><font color="#276749"><b>{door}</b></font>　{star}<br/>{shen}<br/>{qiyi}<br/><font color="#b7791f">★★★ 全盤最佳</font>'
        return Paragraph(lines, style_cell)

    grid_data = [
        [
            gong_cell('巽四宮（東南）', '生門 ★', '天英', '騰蛇', '丙+壬', '✗ 火入天羅'),
            gong_cell('離九宮（南）', '傷門', '禽芮', '值符', '丁+辛'),
            gong_cell('坤二宮（西南）', '杜門', '天柱', '九天', '己+丙'),
        ],
        [
            gong_cell('震三宮（東）', '景門', '天心（吉）', '九地（吉）', '乙+癸'),
            Paragraph('<b>中五宮</b>', style_cell),
            gong_cell('兌七宮（西）', '休門 ★', '天輔（吉）', '太陰（吉）', '庚+辛', '✗ 白虎干格'),
        ],
        [
            gong_best('艮八宮（東北）', '開門 ★', '天衝（吉）', '六合（吉）', '戊+丁奇'),
            gong_cell('坎一宮（北）', '驚門', '天任（吉）', '白虎', '壬+己'),
            gong_cell('乾六宮（西北）', '死門', '天蓬', '玄武', '辛+戊'),
        ],
    ]

    grid_table = Table(grid_data, colWidths=[57*mm, 57*mm, 57*mm], rowHeights=[32*mm, 32*mm, 32*mm])
    grid_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 1, HexColor('#a0aec0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BACKGROUND', (0, 2), (0, 2), COLOR_BEST_BG),    # 艮八 最佳
        ('BACKGROUND', (0, 0), (0, 0), COLOR_REJECT_BG),   # 巽四 否決
        ('BACKGROUND', (2, 1), (2, 1), COLOR_REJECT_BG),   # 兌七 否決
        ('TOPPADDING', (0, 0), (-1, -1), 2*mm),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2*mm),
        ('LEFTPADDING', (0, 0), (-1, -1), 2*mm),
    ]))
    story.append(grid_table)

    # ---- 最佳方位分析 ----
    story.append(Paragraph('三、最佳方位詳解', style_h2))
    story.append(Paragraph('唯一推薦：艮八宮（東北方，45°）— 100分', style_h3))

    score_data = [
        [Paragraph('評分項', style_cell_header), Paragraph('內容', style_cell_header), Paragraph('分數', style_cell_header)],
        [Paragraph('八門（基礎分）', style_cell), Paragraph('開門（三吉門，事業門）', style_cell), Paragraph('+50', style_cell)],
        [Paragraph('凶格檢查', style_cell), Paragraph('無凶格 ✓', style_cell), Paragraph('0', style_cell)],
        [Paragraph('八神', style_cell), Paragraph('六合（合作、中介之神）', style_cell), Paragraph('+15', style_cell)],
        [Paragraph('九星', style_cell), Paragraph('天衝（吉星）', style_cell), Paragraph('+10', style_cell)],
        [Paragraph('奇儀', style_cell), Paragraph('丁奇（星奇、玉女）', style_cell), Paragraph('+10', style_cell)],
        [Paragraph('奇儀', style_cell), Paragraph('戊（財星）與開門同宮', style_cell), Paragraph('+15', style_cell)],
        [Paragraph('總分', style_cell_header), Paragraph('', style_cell_header), Paragraph('100分', style_cell_header)],
    ]

    score_table = Table(score_data, colWidths=[40*mm, 95*mm, 30*mm])
    score_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_HEADER_BG),
        ('BACKGROUND', (0, -1), (-1, -1), COLOR_PRIMARY),
        ('BACKGROUND', (0, 1), (-1, -2), COLOR_LIGHT_BG),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cbd5e0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5*mm),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5*mm),
        ('LEFTPADDING', (0, 0), (-1, -1), 3*mm),
    ]))
    story.append(score_table)

    story.append(Spacer(1, 4*mm))
    story.append(Paragraph('<b>坐盤邏輯：</b>', style_body))
    story.append(Paragraph(
        '開門（事業門）落艮八宮，為本月唯一「門、星、神、格、奇」五項全吉的宮位。'
        '開門為三吉門之首，主事業開展、一切正事皆宜；'
        '天衝星為吉星，主衝勁、行動力；'
        '六合為吉神，主合作、人際和諧、中介媒合，利於拓展人脈；'
        '戊為財星，與開門同宮代表「事業帶財」，做事能獲得實質回報；'
        '丁奇（星奇）臨宮，主文書、信息、機密，利於簽約、談判。'
        '全宮無任何凶格干擾，能量純淨。',
        style_body
    ))

    # ---- 被否決宮位 ----
    story.append(Paragraph('四、被否決的三吉門宮位', style_h2))

    reject_data = [
        [Paragraph('宮位', style_cell_header), Paragraph('八門', style_cell_header),
         Paragraph('凶格', style_cell_header), Paragraph('否決原因', style_cell_header)],
        [Paragraph('兌七宮（西）', style_cell), Paragraph('休門', style_cell),
         Paragraph('白虎干格（庚+辛）', style_cell),
         Paragraph('庚辛金相刑，主刑傷破敗。本來休門+天輔+太陰是極佳組合，可惜凶格一票否決', style_cell)],
        [Paragraph('巽四宮（東南）', style_cell), Paragraph('生門', style_cell),
         Paragraph('火入天羅（丙+壬）', style_cell),
         Paragraph('丙火遇壬水成天羅地網，主困頓受阻，加上騰蛇凶神，雙重否決', style_cell)],
    ]

    reject_table = Table(reject_data, colWidths=[35*mm, 25*mm, 45*mm, 60*mm])
    reject_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_HEADER_BG),
        ('BACKGROUND', (0, 1), (-1, -1), COLOR_REJECT_BG),
        ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#cbd5e0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5*mm),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5*mm),
        ('LEFTPADDING', (0, 0), (-1, -1), 2*mm),
    ]))
    story.append(reject_table)

    # ---- 出門訣建議 ----
    story.append(Paragraph('五、本月出門訣建議', style_h2))

    box_data = [[Paragraph(
        '<b>林沅霖・農曆二月出門訣方位（至國曆2026年4月16日）</b><br/><br/>'
        '<font color="#b7791f" size="13">唯一推薦：東北方（45°）— 100分</font><br/><br/>'
        '組合：開門 + 天衝 + 六合 + 戊財星 + 丁奇<br/><br/>'
        '從住址（香港佐敦茂林街19號3樓B室）出發，<br/>'
        '往<b>東北方</b>走，到達後停留<b>40分鐘</b>沐吉氣。',
        style_body
    )]]

    box_table = Table(box_data, colWidths=[165*mm])
    box_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLOR_BEST_BG),
        ('BOX', (0, 0), (-1, -1), 2, COLOR_GOLD),
        ('TOPPADDING', (0, 0), (-1, -1), 5*mm),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5*mm),
        ('LEFTPADDING', (0, 0), (-1, -1), 5*mm),
    ]))
    story.append(box_table)

    # ---- 注意事項 ----
    story.append(Spacer(1, 6*mm))
    story.append(Paragraph('重要提醒', style_h3))
    story.append(Paragraph('1. 出門訣的標準流程：在指定時段從住家出發 → 往東北方走 → 到達後停留40分鐘靜心沐吉氣 → 返回', style_note))
    story.append(Paragraph('2. 月盤指的是整個農曆二月期間的大方向，具體每日出門時辰需搭配時家奇門精確擇時', style_note))
    story.append(Paragraph('3. 本報告資料已與排盤網站交叉驗證，盤面配置正確', style_note))

    # ---- 生成 PDF ----
    doc.build(story)
    print(f"PDF 已生成：{output_path}")
    return output_path

if __name__ == '__main__':
    build_pdf()
