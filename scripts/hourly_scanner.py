#!/usr/bin/env python3
"""
時家奇門出門訣掃描器（大師級版本）
掃描指定日期範圍和時辰，找出最佳出門時機
支援月時層疊分析、年命宮、驛馬星等完整判斷
"""

from datetime import datetime, timedelta
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from monthly_qimen import (
    TIANGAN, DIZHI, JIAZI_60, LIUJIA, LIUYI_SANQI,
    JIUGONG, GONG_NUM, GONG_DIRECTION, GONG_WUXING,
    JIUXING_ORIG, XING_ORIG_GONG, XING_WUXING,
    BAMEN_ORIG, MEN_ORIG_GONG, MEN_WUXING,
    BASHEN_YINDUN, SANJIMEN, JIXING, JISHEN,
    CLOCKWISE, DUICHONG,
    WUXING_SHENG, WUXING_KE, wuxing_relation,
    YUELING_WUXING, WANGSHUAI_COEFF,
    get_wangshuai, get_wangshuai_coeff,
    XUNKONG, DIZHI_GONG, get_xunkong, get_kongwang_gongs,
    check_fuyin, check_fanyin, check_men_fuyin, check_men_fanyin,
    XIONGGE, SANQI_RUMU, LIUYI_JIXING,
    check_xiongge, check_sanqi_rumu, check_liuyi_jixing,
    JIGE, check_jige, check_yunu_shoumen, check_jiudun, check_sanqi_guiren,
    check_menpo,
    YIMA, get_yima_gong,
    get_nianming_gong, score_nianming,
    find_xun, find_dun_gan,
    score_gong,
)

# ============================================
# 陽遁地盤（時家奇門用，與月家陰遁不同）
# ============================================

LUOSHU_FORWARD = [1, 8, 3, 4, 9, 2, 7, 6]
LUOSHU_REVERSE = [1, 6, 7, 2, 9, 4, 3, 8]

def dipan_yangdun(ju):
    """陽遁地盤：六儀三奇按順洛書序排列"""
    start_gong = 2 if ju == 5 else ju
    start_idx = LUOSHU_FORWARD.index(start_gong)
    ordered = [LUOSHU_FORWARD[(start_idx + i) % 8] for i in range(9)]
    result = {}
    for i, gan in enumerate(LIUYI_SANQI):
        result[JIUGONG[ordered[i] - 1]] = gan
    if ju == 5:
        result['中五'] = result['坤二']
    return result

def dipan_yindun(ju):
    """陰遁地盤：六儀三奇按逆洛書序排列"""
    start_gong = 2 if ju == 5 else ju
    start_idx = LUOSHU_REVERSE.index(start_gong)
    ordered = [LUOSHU_REVERSE[(start_idx + i) % 8] for i in range(9)]
    result = {}
    for i, gan in enumerate(LIUYI_SANQI):
        result[JIUGONG[ordered[i] - 1]] = gan
    if ju == 5:
        result['中五'] = result['坤二']
    return result

# ============================================
# 八神排列
# ============================================

BASHEN_ORDER = ['值符', '騰蛇', '太陰', '六合', '白虎', '玄武', '九地', '九天']

def bashen_arrange(zhifu_gong, dun_type):
    """八神排列：陽遁順時針，陰遁逆時針"""
    target_n = GONG_NUM[zhifu_gong]
    target_idx = CLOCKWISE.index(target_n)
    result = {}
    for i, shen in enumerate(BASHEN_ORDER):
        if dun_type == '陽':
            idx = (target_idx + i) % 8
        else:
            idx = (target_idx - i) % 8
        gong_n = CLOCKWISE[idx]
        result[JIUGONG[gong_n - 1]] = shen
    return result

# ============================================
# 日干支計算
# ============================================

def calc_jd(year, month, day):
    """儒略日計算"""
    y, m = year, month
    if m <= 2:
        y -= 1
        m += 12
    A = y // 100
    B = 2 - A + A // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + day + B - 1524.5

def day_ganzhi_index(date):
    """日干支索引（0-59）"""
    jd = calc_jd(date.year, date.month, date.day)
    return int((jd + 50) % 60)

def day_ganzhi_str(date):
    """日干支字串"""
    return JIAZI_60[day_ganzhi_index(date)]

# ============================================
# 時干支計算
# ============================================

def shi_ganzhi(day_gz_idx, shi_zhi_idx):
    """
    時干支計算（日上起時法）
    甲己日甲子起，乙庚日丙子起，丙辛日戊子起，丁壬日庚子起，戊癸日壬子起
    """
    day_tg = day_gz_idx % 10
    zi_start = {0: 0, 5: 0, 1: 2, 6: 2, 2: 4, 7: 4, 3: 6, 8: 6, 4: 8, 9: 8}
    shi_tg = (zi_start[day_tg] + shi_zhi_idx) % 10
    return TIANGAN[shi_tg] + DIZHI[shi_zhi_idx]

# ============================================
# 節氣與局數（2026年）
# ============================================

# (名稱, 日期, 陰陽遁, 上元局, 中元局, 下元局)
JIEQI_2026 = [
    ('大寒',   datetime(2026, 1, 20),  '陽', 3, 9, 6),
    ('立春',   datetime(2026, 2, 4),   '陽', 8, 5, 2),
    ('雨水',   datetime(2026, 2, 19),  '陽', 9, 6, 3),
    ('驚蟄',   datetime(2026, 3, 6),   '陽', 1, 7, 4),
    ('春分',   datetime(2026, 3, 21),  '陽', 3, 9, 6),
    ('清明',   datetime(2026, 4, 5),   '陽', 4, 1, 7),
    ('穀雨',   datetime(2026, 4, 20),  '陽', 5, 2, 8),
    ('立夏',   datetime(2026, 5, 6),   '陽', 4, 1, 7),
    ('小滿',   datetime(2026, 5, 21),  '陽', 5, 2, 8),
    ('芒種',   datetime(2026, 6, 6),   '陽', 6, 3, 9),
]

def get_jieqi(date):
    """取得日期所在節氣"""
    for i in range(len(JIEQI_2026) - 1, -1, -1):
        if date >= JIEQI_2026[i][1]:
            return JIEQI_2026[i]
    return JIEQI_2026[0]

def get_yuan(day_gz_idx):
    """判斷上中下元（拆補法簡化版）"""
    day_tg = day_gz_idx % 10
    steps = day_tg if day_tg <= 4 else day_tg - 5
    futou_idx = (day_gz_idx - steps) % 60
    futou_dz = DIZHI[futou_idx % 12]
    if futou_dz in '子午卯酉':
        return 0, '上'
    elif futou_dz in '寅申巳亥':
        return 1, '中'
    else:
        return 2, '下'

def get_shijia_ju(date):
    """取得時家奇門局數"""
    day_idx = day_ganzhi_index(date)
    jieqi = get_jieqi(date)
    yuan_idx, yuan_name = get_yuan(day_idx)
    ju = jieqi[3 + yuan_idx]
    dun = jieqi[2]
    return ju, dun, jieqi[0], yuan_name

# ============================================
# 月支近似推算（用於旺衰計算）
# ============================================

def get_month_dizhi(date):
    """根據節氣推算月支"""
    boundaries = [
        (2, 4, '寅'), (3, 6, '卯'), (4, 5, '辰'), (5, 6, '巳'),
        (6, 6, '午'), (7, 7, '未'), (8, 7, '申'), (9, 8, '酉'),
        (10, 8, '戌'), (11, 7, '亥'), (12, 7, '子'), (1, 6, '丑'),
    ]
    for m, d, dz in reversed(boundaries):
        if (date.month > m) or (date.month == m and date.day >= d):
            return dz
    return '丑'

# ============================================
# 時家奇門排盤
# ============================================

def hourly_chart(date, shi_zhi_idx, birth_year_dizhi=None):
    """排時家奇門盤"""
    ju, dun, jieqi_name, yuan_name = get_shijia_ju(date)
    day_idx = day_ganzhi_index(date)
    day_gz = JIAZI_60[day_idx]
    shi_gz = shi_ganzhi(day_idx, shi_zhi_idx)
    month_dz = get_month_dizhi(date)

    # 地盤
    dp = dipan_yangdun(ju) if dun == '陽' else dipan_yindun(ju)

    # 天盤旋轉（用時干支）
    xun_shou = find_xun(shi_gz)
    dun_gan = find_dun_gan(xun_shou)

    zhifu_orig = None
    for gong, gan in dp.items():
        if gan == dun_gan and gong != '中五':
            zhifu_orig = gong
            break
    if not zhifu_orig:
        return None

    zhifu_star = JIUXING_ORIG[zhifu_orig]
    shi_tg = shi_gz[0]
    zhifu_target = None
    for gong, gan in dp.items():
        if gan == shi_tg and gong != '中五':
            zhifu_target = gong
            break
    if not zhifu_target:
        return None

    orig_idx = CLOCKWISE.index(GONG_NUM[zhifu_orig])
    target_idx = CLOCKWISE.index(GONG_NUM[zhifu_target])
    offset = (target_idx - orig_idx) % 8

    # 九星旋轉
    tp = {}
    for gong_name, star in JIUXING_ORIG.items():
        if gong_name == '中五':
            continue
        pos = CLOCKWISE.index(GONG_NUM[gong_name])
        new_pos = (pos + offset) % 8
        new_gong = JIUGONG[CLOCKWISE[new_pos] - 1]
        tp[new_gong] = star
    tp[zhifu_target] = tp.get(zhifu_target, '') + '+天禽'

    # 八門旋轉
    zhishi_door = BAMEN_ORIG[zhifu_orig]
    bm = {}
    for gong_name, door in BAMEN_ORIG.items():
        pos = CLOCKWISE.index(GONG_NUM[gong_name])
        new_pos = (pos + offset) % 8
        new_gong = JIUGONG[CLOCKWISE[new_pos] - 1]
        bm[new_gong] = door

    # 八神
    bs = bashen_arrange(zhifu_target, dun)

    # 天盤干
    tp_gan = {}
    for gong_name in JIUGONG:
        if gong_name == '中五':
            continue
        curr_idx = CLOCKWISE.index(GONG_NUM[gong_name])
        src_idx = (curr_idx - offset) % 8
        src_gong = JIUGONG[CLOCKWISE[src_idx] - 1]
        tp_gan[gong_name] = dp.get(src_gong, '')

    # 空亡（用日干支）
    kongwang_gongs = get_kongwang_gongs(day_gz)

    # 年命宮、驛馬
    nianming_gong = get_nianming_gong(birth_year_dizhi) if birth_year_dizhi else ''
    yima_gong, yima_zhi = get_yima_gong(day_gz[1])

    # 組合各宮資訊
    chart = {}
    for gong in JIUGONG:
        if gong == '中五':
            continue
        d_gan = dp.get(gong, '')
        t_gan = tp_gan.get(gong, '')
        star = tp.get(gong, '')
        door = bm.get(gong, '')
        shen = bs.get(gong, '')

        xiongge = check_xiongge(t_gan, d_gan) if t_gan and d_gan else None
        sanqi_mu = check_sanqi_rumu(t_gan, gong)
        liuyi_jx = check_liuyi_jixing(t_gan, gong)
        jige = check_jige(t_gan, d_gan) if t_gan and d_gan else None
        yunu = check_yunu_shoumen(door, shen, t_gan)
        jiudun = check_jiudun(t_gan, door, shen, gong, star)
        sanqi_gr = check_sanqi_guiren(t_gan, gong)
        menpo_desc, menpo_score = check_menpo(door, gong)

        is_kongwang = gong in kongwang_gongs
        men_ws_coeff, men_ws_state = get_wangshuai_coeff(
            MEN_WUXING.get(door, '土'), month_dz)

        is_jimen = door in SANJIMEN
        clean_star = star.replace('+天禽', '').replace('(+天禽)', '').strip()
        is_jixing = clean_star in JIXING
        is_jishen = shen in JISHEN

        direction, angle = GONG_DIRECTION[gong]

        chart[gong] = {
            'direction': direction, 'angle': angle,
            'dipan_gan': d_gan, 'tianpan_gan': t_gan,
            'star': star.replace('+天禽', '(+天禽)') if '+天禽' in star else star,
            'door': door, 'shen': shen,
            'xiongge': xiongge, 'sanqi_rumu': sanqi_mu, 'liuyi_jixing': liuyi_jx,
            'jige': jige, 'yunu_shoumen': yunu, 'jiudun': jiudun, 'sanqi_guiren': sanqi_gr,
            'menpo': menpo_desc, 'menpo_score': menpo_score,
            'xing_fuyin': check_fuyin(star, gong), 'xing_fanyin': check_fanyin(star, gong),
            'men_fuyin': check_men_fuyin(door, gong), 'men_fanyin': check_men_fanyin(door, gong),
            'kongwang': is_kongwang,
            'men_wangshuai': men_ws_state, 'men_ws_coeff': men_ws_coeff,
            'is_jimen': is_jimen, 'is_jixing': is_jixing, 'is_jishen': is_jishen,
            'is_yima': (gong == yima_gong),
        }

    return {
        'date': date, 'day_gz': day_gz, 'shi_gz': shi_gz,
        'shi_zhi_idx': shi_zhi_idx,
        'ju': ju, 'dun': dun, 'jieqi': jieqi_name, 'yuan': yuan_name,
        'zhifu_star': zhifu_star, 'zhifu_gong': zhifu_target,
        'zhishi_door': zhishi_door,
        'kongwang_gongs': kongwang_gongs,
        'nianming_gong': nianming_gong,
        'yima_gong': yima_gong,
        'chart': chart,
        'month_dz': month_dz,
    }

# ============================================
# 掃描器
# ============================================

def scan(start_date, end_date, shi_list, birth_year_dizhi=None, monthly_best_gong=None):
    """
    掃描指定範圍，找出最佳出門時辰
    shi_list: 時辰地支索引列表（0=子, 11=亥）
    monthly_best_gong: 月盤最佳宮位（層疊加分）
    """
    WEEKDAYS = ['一', '二', '三', '四', '五', '六', '日']
    results = []
    current = start_date

    while current <= end_date:
        for shi_idx in shi_list:
            chart = hourly_chart(current, shi_idx, birth_year_dizhi)
            if not chart:
                continue

            # 找每個宮位的最佳得分
            best_score = -999
            best_gong = None
            best_data = None
            best_reasons = None

            for gong, data in chart['chart'].items():
                sc, reasons = score_gong(gong, data, chart.get('nianming_gong', ''))

                # 月時同吉加成
                if monthly_best_gong and gong == monthly_best_gong and sc > 0 and data['is_jimen']:
                    sc += 25
                    reasons.append(f'月時同吉({gong})(+25)')

                # 驛馬臨吉門加成
                if data.get('is_yima') and data['is_jimen'] and sc > 0:
                    sc += 10
                    reasons.append('驛馬臨吉門(+10)')

                if sc > best_score:
                    best_score = sc
                    best_gong = gong
                    best_data = data
                    best_reasons = reasons

            if best_score > 0:
                # 時辰時間
                start_h = (shi_idx * 2 + 23) % 24
                end_h = (start_h + 2) % 24

                # 判斷補運類型
                fortune_type = []
                if best_data['door'] == '生門':
                    fortune_type.append('正財')
                    if best_data['tianpan_gan'] == '戊' or best_data['dipan_gan'] == '戊':
                        fortune_type.append('偏財')
                if best_data['door'] == '開門':
                    fortune_type.append('工作')
                if best_data['door'] == '休門':
                    fortune_type.append('貴人')
                if best_data['shen'] == '六合':
                    fortune_type.append('人脈')
                if best_data['shen'] == '值符':
                    fortune_type.append('貴人')

                wd = WEEKDAYS[current.weekday()]
                results.append({
                    'date': current,
                    'date_str': f"{current.month}/{current.day}（週{wd}）",
                    'shi_name': DIZHI[shi_idx] + '時',
                    'shi_gz': chart['shi_gz'],
                    'day_gz': chart['day_gz'],
                    'time_range': f"{start_h:02d}:00-{end_h:02d}:00",
                    'ju': f"{'陽' if chart['dun'] == '陽' else '陰'}{chart['ju']}局",
                    'jieqi': chart['jieqi'],
                    'yuan': chart['yuan'],
                    'best_gong': best_gong,
                    'best_data': best_data,
                    'score': best_score,
                    'reasons': best_reasons,
                    'kongwang': chart['kongwang_gongs'],
                    'yima_gong': chart['yima_gong'],
                    'monthly_match': (best_gong == monthly_best_gong) if monthly_best_gong else False,
                    'fortune_type': fortune_type,
                })

        current += timedelta(days=1)

    results.sort(key=lambda x: x['score'], reverse=True)
    return results

# ============================================
# 主程序：何宣逸 農曆三月掃描
# ============================================

if __name__ == '__main__':
    start = datetime(2026, 4, 17)
    end = datetime(2026, 5, 16)

    print("=" * 90)
    print("何宣逸 農曆三月（壬辰月）時盤出門訣掃描")
    print(f"掃描範圍：{start.strftime('%Y-%m-%d')} 至 {end.strftime('%Y-%m-%d')}")
    print("掃描時辰：亥時（21:00-23:00）、子時（23:00-01:00）")
    print("月盤最佳方位：乾六宮（西北）— 生門旺態 75分")
    print("年命宮：離九宮（午年生，火）")
    print("=" * 90)

    results = scan(
        start, end,
        shi_list=[11, 0],       # 亥時、子時
        birth_year_dizhi='午',   # 庚午年
        monthly_best_gong='乾六', # 月盤最佳
    )

    total = len(results)
    print(f"\n共掃描 60 個盤面，其中 {total} 個有三吉門可用\n")

    # Top 15
    print(f"{'排名':<3} {'日期':<12} {'時辰':<4} {'時間':<12} {'方位':<6} {'門':<4} "
          f"{'旺衰':<3} {'星':<8} {'神':<4} {'分數':<5} {'同吉':<4} {'補運類型'}")
    print("-" * 100)

    for i, r in enumerate(results[:15], 1):
        d = r['best_data']
        match = '🌟' if r['monthly_match'] else '  '
        ft = '/'.join(r['fortune_type']) if r['fortune_type'] else '—'
        print(f"{i:<3} {r['date_str']:<12} {r['shi_name']:<4} {r['time_range']:<12} "
              f"{d['direction']:<6} {d['door']:<4} {d['men_wangshuai']:<3} "
              f"{d['star']:<8} {d['shen']:<4} {r['score']:<5} {match:<4} {ft}")

    # Top 5 坐盤邏輯
    print(f"\n{'=' * 90}")
    print("Top 5 詳細坐盤邏輯")
    print("=" * 90)

    for i, r in enumerate(results[:5], 1):
        d = r['best_data']
        print(f"\n{'─' * 90}")
        print(f"第{i}名：{r['date_str']} {r['shi_name']}（{r['time_range']}）— {r['score']}分")
        print(f"{'─' * 90}")
        print(f"  局數：{r['ju']}（{r['jieqi']} {r['yuan']}元）")
        print(f"  日干支：{r['day_gz']}　時干支：{r['shi_gz']}")
        print(f"  最佳宮位：{r['best_gong']}（{d['direction']}，{d['angle']}）")
        print(f"  組合：{d['door']} + {d['star']} + {d['shen']}")
        print(f"  天盤干：{d['tianpan_gan']}　地盤干：{d['dipan_gan']}")
        print(f"  旺衰：{d['door']}{d['men_wangshuai']}（×{d['men_ws_coeff']}）")
        if r['monthly_match']:
            print(f"  🌟 月時同吉！方位與月盤乾六宮一致，能量疊加")
        if d.get('is_yima'):
            print(f"  🐴 驛馬臨此宮，出行動力強")
        if d.get('kongwang'):
            print(f"  ⚠ 此宮逢空亡")

        # 格局
        ge = []
        if d.get('jige'): ge.append(d['jige'])
        if d.get('yunu_shoumen'): ge.append('玉女守門')
        for dn in d.get('jiudun', []): ge.append(dn)
        if d.get('sanqi_guiren'): ge.append(d['sanqi_guiren'])
        if ge:
            print(f"  ★ 吉格：{'、'.join(ge)}")

        print(f"  補運類型：{'/'.join(r['fortune_type']) if r['fortune_type'] else '—'}")
        print(f"  評分明細：")
        for reason in r['reasons']:
            print(f"    · {reason}")

    # 按補運類型分類
    print(f"\n{'=' * 90}")
    print("按補運類型分類（前3名）")
    print("=" * 90)

    for ftype in ['正財', '工作', '貴人']:
        filtered = [r for r in results if ftype in r.get('fortune_type', [])]
        print(f"\n【{ftype}運】Top 3：")
        if not filtered:
            print("  無可用時辰")
            continue
        for i, r in enumerate(filtered[:3], 1):
            d = r['best_data']
            match = '🌟' if r['monthly_match'] else ''
            print(f"  {i}. {r['date_str']} {r['shi_name']}（{r['time_range']}）"
                  f"→ {d['direction']} {d['door']}+{d['star']}+{d['shen']} "
                  f"— {r['score']}分 {match}")

    print(f"\n⚠ 以上結果為程式計算，建議將 Top 5 在 yixinsoft.com 交叉驗證後再執行。")
