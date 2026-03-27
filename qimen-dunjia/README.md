# 奇門遁甲出門訣與事件盤分析系統

## 概述

本倉庫為奇門遁甲分析系統的完整知識庫與工具集，涵蓋七種盤型的理論、排盤方法、實戰案例和自動化腳本。

## 目錄結構

```
qimen-dunjia/
├── README.md                    ← 本文件
├── skill/                       ← Manus AI 技能文件（可直接部署）
│   ├── SKILL.md                 ← 技能主文件（出門訣+事件盤完整邏輯）
│   ├── references/              ← 參考文檔
│   │   ├── shenke_method.md     ← 神刻奇門完整排盤方法
│   │   ├── feigong_method.md    ← 飛宮小奇門完整排盤方法
│   │   ├── qimen_types.md       ← 七種奇門盤型完整比較
│   │   └── case_2026_march.md   ← 實戰案例記錄
│   └── scripts/
│       └── calc_bearing.py      ← 方位角精確計算腳本
├── research/                    ← 研究筆記與學習資料
│   ├── shenke_research_notes.md ← 神刻奇門研究筆記
│   ├── feigong_research_notes.md← 飛宮小奇門研究筆記
│   ├── shenke_feigong_complete_guide.md ← 完整學習指南
│   ├── qimen_types_comparison.md← 七種盤型比較文檔
│   └── book_core_knowledge.md   ← 《香港賽馬煉金術》核心知識
└── cases/                       ← 歷史分析案例
    └── case_2026_march.md       ← 2026年3月案例
```

## 支援的盤型

| 盤型 | 時間精度 | 主要用途 | 排盤網址 |
|:---|:---|:---|:---|
| 神刻奇門 | 12分鐘/局 | 極短時間精確事件 | yixinsoft.com/qimen/shenke |
| 時家奇門 | 2小時/局 | 出門訣、日常問事 | yixinsoft.com/qimen/shi |
| 日家奇門 | 1天/局 | 當日運勢、擇日 | yixinsoft.com/qimen/ri |
| 月家奇門 | 1個月/局 | 月度出門訣 | yixinsoft.com/qimen/yue |
| 年家奇門 | 1年/局 | 年度大方向 | yixinsoft.com/qimen/nian |
| 飛宮小奇門 | 2小時/局 | 快速占問 | yixinsoft.com/qimen/feigong |
| 陰盤奇門 | 太陰曆 | 風水調整 | yixinsoft.com/qimen/yinpan |

## 使用方式

### 在 Manus AI 中使用

將 `skill/` 目錄部署為 Manus AI 技能，即可在對話中調用：

- 「幫我分析這個月的出門訣方位」
- 「為何則興排事件盤，找最佳拓客時機」
- 「用神刻奇門分析今天下午3點的盤面」

### 方位角計算

```bash
python3 skill/scripts/calc_bearing.py <住家緯度> <住家經度> <目的地緯度> <目的地經度>
```

## 持續優化

每次分析後的案例和教訓都會更新到本倉庫，持續優化分析邏輯。
