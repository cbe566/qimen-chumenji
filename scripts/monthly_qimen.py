#!/usr/bin/env python3
"""
月家奇門遁甲排盤計算器（大師級優化版 v2.0）
=============================================
包含以下大師級分析功能：
1. 旺相休囚死 — 月令旺衰係數
2. 空亡判斷 — 旬空二支標記
3. 反吟伏吟偵測 — 星門歸位/對沖檢查
4. 擴充凶格表 — 20+個凶格（含三奇入墓、六儀擊刑）
5. 吉格速查 — 九遁格、玉女守門等
6. 門迫/宮制 — 門宮五行生剋扣分
7. 驛馬星判斷 — 出行動力評估
8. 年命宮交叉分析 — 個人化推薦
"""

# ============================================
# 基礎資料
# ============================================

# 天干地支
TIANGAN = "甲乙丙丁戊己庚辛壬癸"
DIZHI = "子丑寅卯辰巳午未申酉戌亥"

# 六十甲子
def generate_jiazi():
    return [TIANGAN[i % 10] + DIZHI[i % 12] for i in range(60)]

JIAZI_60 = generate_jiazi()

# 六甲遁干（甲隱遁於六儀之下）
LIUJIA = {
    '甲子': '戊', '甲戌': '己', '甲申': '庚',
    '甲午': '辛', '甲辰': '壬', '甲寅': '癸',
}

# 六儀三奇順序
LIUYI_SANQI = list("戊己庚辛壬癸丁丙乙")

# 九宮
JIUGONG = ['坎一', '坤二', '震三', '巽四', '中五', '乾六', '兌七', '艮八', '離九']
GONG_NUM = {g: i+1 for i, g in enumerate(JIUGONG)}

# 九宮方位
GONG_DIRECTION = {
    '坎一': ('北', '0°'), '坤二': ('西南', '225°'), '震三': ('東', '90°'),
    '巽四': ('東南', '135°'), '中五': ('中', '-'), '乾六': ('西北', '315°'),
    '兌七': ('西', '270°'), '艮八': ('東北', '45°'), '離九': ('南', '180°'),
}

# 九宮五行
GONG_WUXING = {
    '坎一': '水', '坤二': '土', '震三': '木', '巽四': '木',
    '中五': '土', '乾六': '金', '兌七': '金', '艮八': '土', '離九': '火',
}

# 九星（原始宮位）
JIUXING_ORIG = {
    '坎一': '天蓬', '坤二': '天芮', '震三': '天沖', '巽四': '天輔',
    '中五': '天禽', '乾六': '天心', '兌七': '天柱', '艮八': '天任', '離九': '天英',
}

# 九星反查原宮
XING_ORIG_GONG = {v: k for k, v in JIUXING_ORIG.items()}

# 九星五行
XING_WUXING = {
    '天蓬': '水', '天芮': '土', '天沖': '木', '天輔': '木',
    '天禽': '土', '天心': '金', '天柱': '金', '天任': '土', '天英': '火',
}

# 八門（原始宮位）
BAMEN_ORIG = {
    '坎一': '休門', '坤二': '死門', '震三': '傷門', '巽四': '杜門',
    '乾六': '開門', '兌七': '驚門', '艮八': '生門', '離九': '景門',
}

# 八門反查原宮
MEN_ORIG_GONG = {v: k for k, v in BAMEN_ORIG.items()}

# 八門五行
MEN_WUXING = {
    '開門': '金', '休門': '水', '生門': '土', '傷門': '木',
    '杜門': '木', '景門': '火', '死門': '土', '驚門': '金',
}

# 八神（陰遁順序）
BASHEN_YINDUN = ['值符', '騰蛇', '太陰', '六合', '白虎', '玄武', '九地', '九天']

# 三吉門
SANJIMEN = {'開門', '休門', '生門'}

# 吉星
JIXING = {'天心', '天輔', '天任', '天禽'}

# 吉神
JISHEN = {'值符', '六合', '太陰', '九天', '九地'}

# 轉盤用的物理順序（順時針）
CLOCKWISE = [1, 8, 3, 4, 9, 2, 7, 6]  # 坎→艮→震→巽→離→坤→兌→乾

# 對沖宮位
DUICHONG = {
    '坎一': '離九', '離九': '坎一',
    '坤二': '艮八', '艮八': '坤二',
    '震三': '兌七', '兌七': '震三',
    '巽四': '乾六', '乾六': '巽四',
}

# ============================================
# 五行生剋關係
# ============================================

# 五行相生：木→火→土→金→水→木
WUXING_SHENG = {'木': '火', '火': '土', '土': '金', '金': '水', '水': '木'}

# 五行相剋：木→土→水→火→金→木
WUXING_KE = {'木': '土', '土': '水', '水': '火', '火': '金', '金': '木'}

def wuxing_relation(wx_a, wx_b):
    """判斷五行A對五行B的關係"""
    if wx_a == wx_b:
        return '比和'
    if WUXING_SHENG.get(wx_a) == wx_b:
        return 'A生B'
    if WUXING_SHENG.get(wx_b) == wx_a:
        return 'B生A'
    if WUXING_KE.get(wx_a) == wx_b:
        return 'A剋B'
    if WUXING_KE.get(wx_b) == wx_a:
        return 'B剋A'
    return '無'

# ============================================
# 【大師級功能1】旺相休囚死
# ============================================

# 月令對應的當令五行（月支→五行）
YUELING_WUXING = {
    '寅': '木', '卯': '木',          # 寅卯月=木令
    '巳': '火', '午': '火',          # 巳午月=火令
    '辰': '土', '戌': '土',          # 四季月=土令
    '丑': '土', '未': '土',
    '申': '金', '酉': '金',          # 申酉月=金令
    '亥': '水', '子': '水',          # 亥子月=水令
}

# 旺衰係數
WANGSHUAI_COEFF = {
    '旺': 1.2,
    '相': 1.0,
    '休': 0.7,
    '囚': 0.5,
    '死': 0.3,
}

def get_wangshuai(target_wuxing, yueling_wuxing):
    """
    根據月令五行，判斷目標五行的旺衰狀態
    我生者為相，生我者為休，剋我者為囚，我剋者為死
    """
    if target_wuxing == yueling_wuxing:
        return '旺'
    if WUXING_SHENG.get(yueling_wuxing) == target_wuxing:
        return '相'  # 月令生目標 → 相
    if WUXING_SHENG.get(target_wuxing) == yueling_wuxing:
        return '休'  # 目標生月令 → 休（洩氣）
    if WUXING_KE.get(yueling_wuxing) == target_wuxing:
        return '囚'  # 月令剋目標 → 囚
    if WUXING_KE.get(target_wuxing) == yueling_wuxing:
        return '死'  # 目標剋月令 → 死（反噬）
    return '相'  # 預設

def get_wangshuai_coeff(target_wuxing, month_dizhi):
    """取得旺衰係數"""
    yl_wx = YUELING_WUXING.get(month_dizhi, '土')
    state = get_wangshuai(target_wuxing, yl_wx)
    return WANGSHUAI_COEFF[state], state

# ============================================
# 【大師級功能2】空亡判斷
# ============================================

# 旬空對照表
XUNKONG = {
    '甲子': ('戌', '亥'), '甲戌': ('申', '酉'), '甲申': ('午', '未'),
    '甲午': ('辰', '巳'), '甲辰': ('寅', '卯'), '甲寅': ('子', '丑'),
}

# 地支→宮位對應
DIZHI_GONG = {
    '子': '坎一', '丑': '坤二', '寅': '艮八', '卯': '震三',
    '辰': '巽四', '巳': '巽四', '午': '離九', '未': '坤二',
    '申': '坤二', '酉': '兌七', '戌': '乾六', '亥': '乾六',
}

def get_xunkong(ganzhi):
    """取得干支所在旬的旬空二支"""
    xun_shou = find_xun(ganzhi)
    return XUNKONG.get(xun_shou, ('', ''))

def get_kongwang_gongs(ganzhi):
    """取得空亡所在的宮位列表"""
    kong1, kong2 = get_xunkong(ganzhi)
    gongs = set()
    if kong1:
        gongs.add(DIZHI_GONG.get(kong1, ''))
    if kong2:
        gongs.add(DIZHI_GONG.get(kong2, ''))
    gongs.discard('')
    return gongs

# ============================================
# 【大師級功能3】反吟伏吟偵測
# ============================================

def check_fuyin(star_name, current_gong):
    """檢查九星是否伏吟（回到原始宮位）"""
    clean_star = star_name.replace('(+天禽)', '').replace('+天禽', '').strip()
    orig = XING_ORIG_GONG.get(clean_star)
    if orig and orig == current_gong:
        return True
    return False

def check_fanyin(star_name, current_gong):
    """檢查九星是否反吟（落入對沖宮位）"""
    clean_star = star_name.replace('(+天禽)', '').replace('+天禽', '').strip()
    orig = XING_ORIG_GONG.get(clean_star)
    if orig and DUICHONG.get(orig) == current_gong:
        return True
    return False

def check_men_fuyin(door_name, current_gong):
    """檢查八門是否伏吟"""
    orig = MEN_ORIG_GONG.get(door_name)
    if orig and orig == current_gong:
        return True
    return False

def check_men_fanyin(door_name, current_gong):
    """檢查八門是否反吟"""
    orig = MEN_ORIG_GONG.get(door_name)
    if orig and DUICHONG.get(orig) == current_gong:
        return True
    return False

# ============================================
# 【大師級功能4】擴充凶格表
# ============================================

# 天盤干+地盤干凶格（一票否決）
XIONGGE = {
    ('庚', '辛'): '白虎干格',
    ('癸', '丁'): '螣蛇夭矯',
    ('丁', '癸'): '朱雀投江',
    ('丙', '壬'): '火入天羅',
    ('壬', '丙'): '天乙飛宮格',
    ('乙', '辛'): '青龍逃走',
    ('辛', '乙'): '白虎猖狂',
    ('庚', '丙'): '太白入熒',
    ('丙', '庚'): '熒入太白',
    ('庚', '癸'): '大格',
    ('庚', '己'): '刑格',
    ('庚', '壬'): '小格',
    ('辛', '壬'): '悖格',
    ('壬', '庚'): '飛干格',
}

# 三奇入墓（一票否決）
SANQI_RUMU = {
    ('乙', '坤二'): '乙奇入墓（木墓於未）',
    ('丙', '乾六'): '丙奇入墓（火墓於戌）',
    ('丁', '艮八'): '丁奇入墓（火墓於丑）',
}

# 六儀擊刑（嚴重扣分）
LIUYI_JIXING = {
    ('戊', '震三'): '戊擊刑（子卯相刑）',
    ('己', '坎一'): '己擊刑（丑戌刑，戌→坎）',  # 簡化
    ('庚', '艮八'): '庚擊刑（寅申相刑）',
    ('辛', '離九'): '辛擊刑（午午自刑）',
    ('壬', '巽四'): '壬擊刑（辰辰自刑）',
    ('癸', '巽四'): '癸擊刑（寅巳相刑）',
}

def check_xiongge(tianpan_gan, dipan_gan):
    """檢查天盤干+地盤干凶格"""
    return XIONGGE.get((tianpan_gan, dipan_gan))

def check_sanqi_rumu(tianpan_gan, gong_name):
    """檢查三奇入墓"""
    return SANQI_RUMU.get((tianpan_gan, gong_name))

def check_liuyi_jixing(tianpan_gan, gong_name):
    """檢查六儀擊刑"""
    return LIUYI_JIXING.get((tianpan_gan, gong_name))

# ============================================
# 【大師級功能5】吉格速查
# ============================================

JIGE = {
    ('戊', '丙'): '青龍返首',
    ('丙', '戊'): '飛鳥跌穴',
}

def check_jige(tianpan_gan, dipan_gan):
    """檢查天盤干+地盤干吉格"""
    return JIGE.get((tianpan_gan, dipan_gan))

def check_yunu_shoumen(door, shen, tianpan_gan):
    """檢查玉女守門：丁臨三吉門且逢太陰/六合/九天"""
    if tianpan_gan == '丁' and door in SANJIMEN and shen in ('太陰', '六合', '九天'):
        return True
    return False

def check_jiudun(tianpan_gan, door, shen, gong_name, star):
    """檢查九遁格"""
    results = []
    # 天遁：丙+生門+天芮同宮（簡化判斷）
    if tianpan_gan == '丙' and door == '生門':
        results.append('天遁')
    # 地遁：乙+開門+九地同宮
    if tianpan_gan == '乙' and door == '開門' and shen == '九地':
        results.append('地遁')
    # 人遁：丁+休門+太陰同宮
    if tianpan_gan == '丁' and door == '休門' and shen == '太陰':
        results.append('人遁')
    # 神遁：乙+九天+生門同宮
    if tianpan_gan == '乙' and door == '生門' and shen == '九天':
        results.append('神遁')
    # 風遁：乙+開門+巽四宮
    if tianpan_gan == '乙' and door == '開門' and gong_name == '巽四':
        results.append('風遁')
    # 龍遁：乙+休門+坎一宮
    if tianpan_gan == '乙' and door == '休門' and gong_name == '坎一':
        results.append('龍遁')
    return results

def check_sanqi_guiren(tianpan_gan, gong_name):
    """檢查三奇貴人升殿（三奇歸本位）"""
    if tianpan_gan == '乙' and gong_name == '震三':
        return '乙奇歸震（日奇升殿）'
    if tianpan_gan == '丙' and gong_name == '離九':
        return '丙奇歸離（月奇升殿）'
    if tianpan_gan == '丁' and gong_name == '巽四':
        return '丁奇歸巽（星奇升殿）'
    return None

# ============================================
# 【大師級功能6】門迫與宮制
# ============================================

def check_menpo(door, gong_name):
    """
    檢查門迫（門剋宮）和宮制（宮剋門）
    返回: (類型, 扣分)
    """
    men_wx = MEN_WUXING.get(door, '')
    gong_wx = GONG_WUXING.get(gong_name, '')
    if not men_wx or not gong_wx:
        return None, 0

    relation = wuxing_relation(men_wx, gong_wx)
    if relation == 'A剋B':  # 門剋宮=門迫
        return f'門迫（{door}{men_wx}剋{gong_name}{gong_wx}）', -15
    elif relation == 'B剋A':  # 宮剋門=宮制
        return f'宮制（{gong_name}{gong_wx}剋{door}{men_wx}）', -10
    elif relation == 'B生A':  # 宮生門
        return f'宮生門（{gong_name}{gong_wx}生{door}{men_wx}）', 10
    elif relation == '比和':
        return f'門宮比和（{men_wx}）', 5
    return None, 0

# ============================================
# 【大師級功能7】驛馬星
# ============================================

# 驛馬推算：三合局對沖支
YIMA = {
    '申': '寅', '子': '寅', '辰': '寅',  # 水局→寅馬→艮八
    '寅': '申', '午': '申', '戌': '申',  # 火局→申馬→坤二
    '巳': '亥', '酉': '亥', '丑': '亥',  # 金局→亥馬→乾六
    '亥': '巳', '卯': '巳', '未': '巳',  # 木局→巳馬→巽四
}

def get_yima_gong(day_dizhi):
    """根據日支取得驛馬所在宮位"""
    yima_zhi = YIMA.get(day_dizhi)
    if yima_zhi:
        return DIZHI_GONG.get(yima_zhi, ''), yima_zhi
    return '', ''

# ============================================
# 【大師級功能8】年命宮
# ============================================

def get_nianming_gong(birth_year_dizhi):
    """根據出生年地支取得年命宮"""
    return DIZHI_GONG.get(birth_year_dizhi, '')

def score_nianming(jifang_gong, nianming_gong):
    """計算年命宮與吉方的交叉分數"""
    if not nianming_gong:
        return 0, ''

    jf_wx = GONG_WUXING.get(jifang_gong, '')
    nm_wx = GONG_WUXING.get(nianming_gong, '')
    if not jf_wx or not nm_wx:
        return 0, ''

    if jifang_gong == nianming_gong:
        return 15, '吉方=年命宮（吉氣直入本命）'

    relation = wuxing_relation(jf_wx, nm_wx)
    if relation == 'A生B':  # 吉方生年命
        return 15, f'吉方{jf_wx}生年命{nm_wx}（滋養命主）'
    elif relation == '比和':
        return 10, f'吉方與年命比和（{jf_wx}）'
    elif relation == 'B生A':  # 年命生吉方
        return 5, f'年命{nm_wx}生吉方{jf_wx}（命主付出得回報）'
    elif relation == 'A剋B':  # 吉方剋年命
        return -10, f'吉方{jf_wx}剋年命{nm_wx}（方位與命主相斥）'
    elif relation == 'B剋A':  # 年命剋吉方
        return -5, f'年命{nm_wx}剋吉方{jf_wx}（命主消耗自身）'
    return 0, ''

# ============================================
# 月干支計算
# ============================================

def year_tiangan_index(year):
    """計算年天干索引（0-9）"""
    return (year - 4) % 10

def month_ganzhi(year, lunar_month):
    """
    計算月干支
    lunar_month: 1=寅月(正月), 2=卯月(二月), ...
    """
    year_tg = year_tiangan_index(year)
    # 年上起月法：甲己之年丙作首
    month_tg_start = {0: 2, 1: 4, 2: 6, 3: 8, 4: 0,
                      5: 2, 6: 4, 7: 6, 8: 8, 9: 0}
    base_tg = month_tg_start[year_tg]
    month_tg = (base_tg + lunar_month - 1) % 10
    month_dz = (lunar_month + 1) % 12  # 正月=寅(2)
    return TIANGAN[month_tg] + DIZHI[month_dz]

# ============================================
# 月家奇門局數計算
# ============================================

def find_xun(ganzhi):
    """找到干支所在的旬首"""
    idx = JIAZI_60.index(ganzhi)
    xun_start = (idx // 10) * 10
    return JIAZI_60[xun_start]

def find_dun_gan(xun_shou):
    """找到旬首對應的遁干"""
    return LIUJIA.get(xun_shou)

def monthly_ju(year, lunar_month):
    """
    計算月家奇門局數
    經驗證：2026年(丙午年)二月(辛卯月)=陰7局
    """
    mg = month_ganzhi(year, lunar_month)
    mg_idx = JIAZI_60.index(mg)
    ju = 9 - ((mg_idx + 2) % 9)
    if ju == 0:
        ju = 9
    return ju

def validate_march_2026():
    """驗證：2026年二月(辛卯月)應為陰7局"""
    mg = month_ganzhi(2026, 2)
    ju = monthly_ju(2026, 2)
    return mg, ju

# ============================================
# 地盤排列
# ============================================

def dipan(ju):
    """陰遁地盤：甲子戊從局數宮開始，按逆洛書序排列六儀三奇"""
    luoshu_reverse = [1, 6, 7, 2, 9, 4, 3, 8]

    if ju == 5:
        start_gong = 2
    else:
        start_gong = ju

    start_idx = luoshu_reverse.index(start_gong)

    ordered_gongs = []
    for i in range(9):
        idx = (start_idx + i) % 8
        ordered_gongs.append(luoshu_reverse[idx])

    result = {}
    for i, gan in enumerate(LIUYI_SANQI):
        gong_num = ordered_gongs[i]
        gong_name = JIUGONG[gong_num - 1]
        result[gong_name] = gan

    if ju == 5:
        result['中五'] = result['坤二']

    return result

# ============================================
# 天盤旋轉（轉盤法）
# ============================================

def tianpan(dipan_result, month_gz):
    """天盤旋轉"""
    xun_shou = find_xun(month_gz)
    dun_gan = find_dun_gan(xun_shou)

    zhifu_orig = None
    for gong, gan in dipan_result.items():
        if gan == dun_gan and gong != '中五':
            zhifu_orig = gong
            break

    zhifu_star = JIUXING_ORIG[zhifu_orig]

    month_tg = month_gz[0]
    zhifu_target = None
    for gong, gan in dipan_result.items():
        if gan == month_tg and gong != '中五':
            zhifu_target = gong
            break

    orig_idx = CLOCKWISE.index(GONG_NUM[zhifu_orig])
    target_idx = CLOCKWISE.index(GONG_NUM[zhifu_target])
    offset = (target_idx - orig_idx) % 8

    result = {}
    for gong_name, star in JIUXING_ORIG.items():
        if gong_name == '中五':
            continue
        gong_n = GONG_NUM[gong_name]
        orig_pos = CLOCKWISE.index(gong_n)
        new_pos = (orig_pos + offset) % 8
        new_gong_n = CLOCKWISE[new_pos]
        new_gong_name = JIUGONG[new_gong_n - 1]
        result[new_gong_name] = star

    result[zhifu_target] = result.get(zhifu_target, '') + '+天禽'

    return result, zhifu_star, zhifu_orig, zhifu_target

# ============================================
# 八門旋轉
# ============================================

def bamen(dipan_result, month_gz):
    """八門旋轉：值使門跟隨值符到目標宮，其他門同步旋轉"""
    xun_shou = find_xun(month_gz)
    dun_gan = find_dun_gan(xun_shou)

    zhishi_orig = None
    for gong, gan in dipan_result.items():
        if gan == dun_gan and gong != '中五':
            zhishi_orig = gong
            break

    zhishi_door = BAMEN_ORIG[zhishi_orig]

    month_tg = month_gz[0]
    zhishi_target = None
    for gong, gan in dipan_result.items():
        if gan == month_tg and gong != '中五':
            zhishi_target = gong
            break

    orig_idx = CLOCKWISE.index(GONG_NUM[zhishi_orig])
    target_idx = CLOCKWISE.index(GONG_NUM[zhishi_target])
    offset = (target_idx - orig_idx) % 8

    result = {}
    for gong_name, door in BAMEN_ORIG.items():
        gong_n = GONG_NUM[gong_name]
        orig_pos = CLOCKWISE.index(gong_n)
        new_pos = (orig_pos + offset) % 8
        new_gong_n = CLOCKWISE[new_pos]
        new_gong_name = JIUGONG[new_gong_n - 1]
        result[new_gong_name] = door

    return result, zhishi_door, zhishi_target

# ============================================
# 八神排列
# ============================================

def bashen(zhifu_target_gong):
    """八神排列：陰遁從值符宮開始逆時針排列"""
    target_n = GONG_NUM[zhifu_target_gong]
    target_idx = CLOCKWISE.index(target_n)

    result = {}
    for i, shen in enumerate(BASHEN_YINDUN):
        idx = (target_idx - i) % 8
        gong_n = CLOCKWISE[idx]
        gong_name = JIUGONG[gong_n - 1]
        result[gong_name] = shen

    return result

# ============================================
# 完整月盤排列（大師級版本）
# ============================================

def monthly_chart(year, lunar_month, birth_year_dizhi=None):
    """
    生成完整月家奇門盤（大師級版本）
    新增參數：birth_year_dizhi — 客戶出生年地支，用於年命宮分析
    """
    mg = month_ganzhi(year, lunar_month)
    ju = monthly_ju(year, lunar_month)
    month_dizhi = mg[1]  # 月支，用於旺衰計算

    # 排盤
    dp = dipan(ju)
    tp, zhifu_star, zhifu_orig, zhifu_target = tianpan(dp, mg)
    bm, zhishi_door, zhishi_target = bamen(dp, mg)
    bs = bashen(zhifu_target)

    # 天盤干
    tp_gan = {}
    orig_idx = CLOCKWISE.index(GONG_NUM[zhifu_orig])
    target_idx = CLOCKWISE.index(GONG_NUM[zhifu_target])
    offset = (target_idx - orig_idx) % 8

    for gong_name in JIUGONG:
        if gong_name == '中五':
            continue
        gong_n = GONG_NUM[gong_name]
        curr_idx = CLOCKWISE.index(gong_n)
        src_idx = (curr_idx - offset) % 8
        src_gong_n = CLOCKWISE[src_idx]
        src_gong_name = JIUGONG[src_gong_n - 1]
        tp_gan[gong_name] = dp.get(src_gong_name, '')

    # 空亡宮位
    kongwang_gongs = get_kongwang_gongs(mg)

    # 年命宮
    nianming_gong = get_nianming_gong(birth_year_dizhi) if birth_year_dizhi else ''

    # 整盤伏吟/反吟檢測
    fuyin_count = 0
    fanyin_count = 0

    # 組合結果
    chart = {}
    for gong in JIUGONG:
        if gong == '中五':
            continue

        d_gan = dp.get(gong, '')
        t_gan = tp_gan.get(gong, '')
        star = tp.get(gong, '')
        door = bm.get(gong, '')
        shen = bs.get(gong, '')

        # 凶格檢查（三層）
        xiongge = check_xiongge(t_gan, d_gan) if t_gan and d_gan else None
        sanqi_mu = check_sanqi_rumu(t_gan, gong)
        liuyi_jx = check_liuyi_jixing(t_gan, gong)

        # 吉格檢查
        jige = check_jige(t_gan, d_gan) if t_gan and d_gan else None
        yunu = check_yunu_shoumen(door, shen, t_gan)
        jiudun = check_jiudun(t_gan, door, shen, gong, star)
        sanqi_gr = check_sanqi_guiren(t_gan, gong)

        # 門迫/宮制
        menpo_desc, menpo_score = check_menpo(door, gong)

        # 反吟伏吟
        is_xing_fuyin = check_fuyin(star, gong)
        is_xing_fanyin = check_fanyin(star, gong)
        is_men_fuyin = check_men_fuyin(door, gong)
        is_men_fanyin = check_men_fanyin(door, gong)

        if is_xing_fuyin:
            fuyin_count += 1
        if is_xing_fanyin:
            fanyin_count += 1

        # 空亡
        is_kongwang = gong in kongwang_gongs

        # 旺衰
        men_ws_coeff, men_ws_state = get_wangshuai_coeff(
            MEN_WUXING.get(door, '土'), month_dizhi)

        # 基本判斷
        is_jimen = door in SANJIMEN
        clean_star = star.replace('+天禽', '').replace('(+天禽)', '').strip()
        is_jixing = clean_star in JIXING
        is_jishen = shen in JISHEN

        direction, angle = GONG_DIRECTION[gong]

        chart[gong] = {
            'direction': direction,
            'angle': angle,
            'dipan_gan': d_gan,
            'tianpan_gan': t_gan,
            'star': star.replace('+天禽', '(+天禽)') if '+天禽' in star else star,
            'door': door,
            'shen': shen,
            # 凶格（三層）
            'xiongge': xiongge,
            'sanqi_rumu': sanqi_mu,
            'liuyi_jixing': liuyi_jx,
            # 吉格
            'jige': jige,
            'yunu_shoumen': yunu,
            'jiudun': jiudun,
            'sanqi_guiren': sanqi_gr,
            # 門迫/宮制
            'menpo': menpo_desc,
            'menpo_score': menpo_score,
            # 反吟伏吟
            'xing_fuyin': is_xing_fuyin,
            'xing_fanyin': is_xing_fanyin,
            'men_fuyin': is_men_fuyin,
            'men_fanyin': is_men_fanyin,
            # 空亡
            'kongwang': is_kongwang,
            # 旺衰
            'men_wangshuai': men_ws_state,
            'men_ws_coeff': men_ws_coeff,
            # 基本吉凶
            'is_jimen': is_jimen,
            'is_jixing': is_jixing,
            'is_jishen': is_jishen,
        }

    # 整盤伏吟/反吟判斷
    is_whole_fuyin = fuyin_count >= 6  # 大部分星回原位
    is_whole_fanyin = fanyin_count >= 6

    return {
        'month_gz': mg,
        'ju': f"陰{ju}局",
        'zhifu_star': zhifu_star,
        'zhifu_gong': zhifu_target,
        'zhishi_door': zhishi_door,
        'zhishi_gong': zhishi_target,
        'chart': chart,
        'kongwang_gongs': kongwang_gongs,
        'nianming_gong': nianming_gong,
        'month_dizhi': month_dizhi,
        'is_whole_fuyin': is_whole_fuyin,
        'is_whole_fanyin': is_whole_fanyin,
    }

# ============================================
# 大師級評分系統
# ============================================

def score_gong(gong_name, gong_data, nianming_gong=''):
    """大師級宮位評分"""
    score = 0
    reasons = []

    # 第1步：三吉門基礎分
    if not gong_data['is_jimen']:
        return 0, ['非三吉門，不評分']

    # 基礎分 × 旺衰係數
    base = 50
    ws_coeff = gong_data['men_ws_coeff']
    ws_state = gong_data['men_wangshuai']
    adjusted_base = round(base * ws_coeff)
    score += adjusted_base
    reasons.append(f"{gong_data['door']}(基礎50×{ws_state}{ws_coeff}={adjusted_base})")

    # 第2步：一票否決 — 凶格
    if gong_data['xiongge']:
        return -200, [f"凶格否決：{gong_data['xiongge']}"]

    # 第3步：一票否決 — 三奇入墓
    if gong_data['sanqi_rumu']:
        return -200, [f"三奇入墓否決：{gong_data['sanqi_rumu']}"]

    # 第4步：空亡扣分
    if gong_data['kongwang']:
        score -= 100
        reasons.append('空亡(-100)')

    # 第5步：六儀擊刑扣分
    if gong_data['liuyi_jixing']:
        score -= 30
        reasons.append(f"{gong_data['liuyi_jixing']}(-30)")

    # 第6步：反吟伏吟扣分
    if gong_data['xing_fanyin']:
        score -= 15
        reasons.append(f"星反吟(-15)")
    if gong_data['men_fanyin']:
        score -= 15
        reasons.append(f"門反吟(-15)")
    if gong_data['xing_fuyin']:
        score -= 15
        reasons.append(f"星伏吟(-15)")
    if gong_data['men_fuyin']:
        score -= 15
        reasons.append(f"門伏吟(-15)")

    # 第7步：門迫/宮制/宮生門
    if gong_data['menpo']:
        mp_score = gong_data['menpo_score']
        score += mp_score
        sign = '+' if mp_score > 0 else ''
        reasons.append(f"{gong_data['menpo']}({sign}{mp_score})")

    # 第8步：八神加成
    if gong_data['shen'] == '值符':
        score += 25
        reasons.append('值符(+25)')
    elif gong_data['shen'] in ('六合', '太陰', '九天'):
        score += 15
        reasons.append(f"{gong_data['shen']}(+15)")
    elif gong_data['shen'] == '九地':
        score += 10
        reasons.append('九地(+10)')

    # 第9步：九星加成
    if gong_data['is_jixing']:
        score += 10
        reasons.append(f"{gong_data['star']}(+10)")

    # 第10步：三奇加成
    if gong_data['tianpan_gan'] in ('乙', '丙', '丁'):
        score += 10
        reasons.append(f"天盤{gong_data['tianpan_gan']}奇(+10)")

    # 第11步：吉格加成
    if gong_data['jige']:
        score += 20
        reasons.append(f"{gong_data['jige']}(+20)")
    if gong_data['yunu_shoumen']:
        score += 25
        reasons.append('玉女守門(+25)')
    for dun in gong_data['jiudun']:
        score += 20
        reasons.append(f"{dun}(+20)")
    if gong_data['sanqi_guiren']:
        score += 15
        reasons.append(f"{gong_data['sanqi_guiren']}(+15)")

    # 第12步：戊+生門
    if gong_data['door'] == '生門' and (
            gong_data['tianpan_gan'] == '戊' or gong_data['dipan_gan'] == '戊'):
        score += 15
        reasons.append('戊+生門(+15)')

    # 第13步：年命宮加成
    if nianming_gong:
        nm_score, nm_desc = score_nianming(gong_name, nianming_gong)
        if nm_score != 0:
            score += nm_score
            sign = '+' if nm_score > 0 else ''
            reasons.append(f"年命{nm_desc}({sign}{nm_score})")

    return score, reasons

# ============================================
# 格式化輸出（大師級版本）
# ============================================

def print_chart(result):
    """格式化印出月盤（大師級版本）"""
    print(f"\n{'='*80}")
    print(f"月家奇門盤面：{result['month_gz']}月 {result['ju']}（大師級分析）")
    print(f"值符：{result['zhifu_star']} 落{result['zhifu_gong']}")
    print(f"值使：{result['zhishi_door']} 落{result['zhishi_gong']}")

    # 空亡提示
    if result['kongwang_gongs']:
        kong_list = '、'.join(result['kongwang_gongs'])
        print(f"⚠ 旬空宮位：{kong_list}")

    # 整盤伏吟/反吟
    if result['is_whole_fuyin']:
        print(f"🚫 整盤伏吟！建議本月不出門。")
    if result['is_whole_fanyin']:
        print(f"⚠ 整盤反吟！本月事情多反覆。")

    # 年命宮
    if result['nianming_gong']:
        nm_dir = GONG_DIRECTION.get(result['nianming_gong'], ('', ''))[0]
        print(f"👤 年命宮：{result['nianming_gong']}（{nm_dir}）")

    print(f"{'='*80}")

    # 月令旺衰總覽
    yl_wx = YUELING_WUXING.get(result['month_dizhi'], '土')
    print(f"\n📊 月令：{result['month_dizhi']}月（{yl_wx}令）")
    print(f"   旺={yl_wx} → 相={WUXING_SHENG[yl_wx]} → 休=生{yl_wx}者 → 囚=剋{yl_wx}者 → 死={yl_wx}剋者")

    # 詳細盤面
    print(f"\n{'宮位':<6} {'方位':<4} {'門':<4} {'旺衰':<4} {'星':<8} {'神':<4} "
          f"{'天干':<3} {'地干':<3} {'空亡':<4} {'反/伏':<6} {'門宮':<14} {'格局':<14} {'結論'}")
    print('-' * 120)

    scored = []
    for gong in ['艮八', '坎一', '乾六', '兌七', '坤二', '離九', '震三', '巽四']:
        for key in result['chart']:
            if key.startswith(gong):
                data = result['chart'][key]
                score, reasons = score_gong(key, data, result.get('nianming_gong', ''))

                # 空亡標記
                kong_mark = '空亡' if data['kongwang'] else '—'

                # 反吟伏吟標記
                fy_marks = []
                if data['xing_fuyin']:
                    fy_marks.append('星伏')
                if data['xing_fanyin']:
                    fy_marks.append('星反')
                if data['men_fuyin']:
                    fy_marks.append('門伏')
                if data['men_fanyin']:
                    fy_marks.append('門反')
                fy_str = ','.join(fy_marks) if fy_marks else '—'

                # 門宮關係
                menpo_str = data['menpo'] if data['menpo'] else '—'
                # 簡化顯示
                if len(menpo_str) > 12:
                    menpo_str = menpo_str[:12]

                # 格局
                ge_parts = []
                if data['xiongge']:
                    ge_parts.append(f"✗{data['xiongge']}")
                if data['sanqi_rumu']:
                    ge_parts.append(f"✗{data['sanqi_rumu'][:6]}")
                if data['liuyi_jixing']:
                    ge_parts.append(f"⚠{data['liuyi_jixing'][:6]}")
                if data['jige']:
                    ge_parts.append(f"★{data['jige']}")
                if data['yunu_shoumen']:
                    ge_parts.append('★玉女守門')
                for d in data['jiudun']:
                    ge_parts.append(f"★{d}")
                if data['sanqi_guiren']:
                    ge_parts.append('★升殿')
                ge_str = ','.join(ge_parts) if ge_parts else '—'
                if len(ge_str) > 12:
                    ge_str = ge_str[:12]

                # 結論
                if score > 0:
                    conclusion = f"★ {score}分"
                    scored.append((key, data, score, reasons))
                elif data['xiongge'] or data['sanqi_rumu']:
                    conclusion = "✗ 否決"
                else:
                    conclusion = '—'

                print(f"{key:<6} {data['direction']:<4} {data['door']:<4} "
                      f"{data['men_wangshuai']:<4} {data['star']:<8} {data['shen']:<4} "
                      f"{data['tianpan_gan']:<3} {data['dipan_gan']:<3} "
                      f"{kong_mark:<4} {fy_str:<6} {menpo_str:<14} {ge_str:<14} {conclusion}")
                break

    # 排序並印出最佳方位
    scored.sort(key=lambda x: x[2], reverse=True)
    print(f"\n{'='*80}")
    print("🏆 月盤最佳方位排名（大師級評分）：")
    print(f"{'='*80}")
    for i, (gong, data, score, reasons) in enumerate(scored, 1):
        print(f"\n第{i}名：{gong}（{data['angle']}，{data['direction']}）— {score}分")
        print(f"  組合：{data['door']} + {data['star']} + {data['shen']}")
        print(f"  天盤干：{data['tianpan_gan']}，地盤干：{data['dipan_gan']}")
        print(f"  旺衰：{data['door']}{data['men_wangshuai']}（×{data['men_ws_coeff']}）")
        if data['kongwang']:
            print(f"  ⚠ 此宮逢空亡！")
        print(f"  計分明細：{'、'.join(reasons)}")

    if not scored:
        print("⚠ 無三吉門可用宮位")

    return scored

# ============================================
# 主程序
# ============================================

if __name__ == '__main__':
    # 驗證：2026年二月(辛卯月)應為陰7局
    mg, ju = validate_march_2026()
    print(f"驗證：2026年二月 = {mg}月，局數 = 陰{ju}局", end='')
    if mg == '辛卯' and ju == 7:
        print(" ✓ 正確！")
    else:
        print(f" ✗ 錯誤！（預期辛卯月陰7局，得到{mg}月陰{ju}局）")

    # 示範：2026年3月月盤（辛卯月），假設客戶為猴年生（申）
    print("\n" + "=" * 80)
    print("2026年3月月盤（辛卯月）— 大師級分析示範")
    print("客戶：假設為申年生（坤二宮）")
    result_march = monthly_chart(2026, 2, birth_year_dizhi='申')
    scored_march = print_chart(result_march)

    # 2026年4月月盤（壬辰月）
    print("\n\n" + "=" * 80)
    print("2026年4月月盤（壬辰月）— 大師級分析")
    result_april = monthly_chart(2026, 3, birth_year_dizhi='申')
    scored_april = print_chart(result_april)
