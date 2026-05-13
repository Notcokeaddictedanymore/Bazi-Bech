# Case A — 戊土生戌月，极旺

> **Bazi-Bench gold Chain-of-Thought case.** Part of the v0.1.1-rc1 release.
> See `examples/README.md` for the overview and cross-cutting analysis.

---

## Case A: 戊土生戌月，极旺

### A.1 输入

```json
{
  "case_id": "A_strong_earth_xu_month",
  "birth_datetime": "1986-10-23T11:30:00+08:00",
  "gender": "male",
  "calendar_type": "solar",
  "given_pillars": {
    "year": "丙午",
    "month": "戊戌",
    "day": "戊辰",
    "hour": "丁巳"
  },
  "task_tier": 4,
  "question": "完整推算此命的日主强弱、格局、喜用忌神"
}
```

### A.2 Reference run (`strength.py` 输出)

```
四柱:    丙午 / 戊戌 / 戊辰 / 丁巳
日主:    戊

S_deling (得令): +25
S_dedi   (得地): +15
S_deshi  (得势): +47
  逐字明细:
    年干      丙 → 偏印 +5
    月干      戊 → 比肩 +5
    时干      丁 → 正印 +5
    年支本气  丁 → 正印 +8
    年支中气  己 → 劫财 +3
    月支本气  戊 → 比肩 +8
    月支中气  辛 → 伤官 -2
    月支余气  丁 → 正印 +3
    日支本气  戊 → 比肩 +8
    日支中气  乙 → 正官 -3
    日支余气  癸 → 正财 -2
    时支本气  丙 → 偏印 +8
    时支中气  庚 → 食神 -2
    时支余气  戊 → 比肩 +3
S_modifier:     +0
S_total:        +87
标签:           极旺
```

### A.3 标准 CoT trace

```json
{
  "task_tier": 4,
  "reasoning_steps": [
    {"step_id": 1, "step_name": "取四柱", "rule_invoked": "Tier 1",
     "operation": "given_pillars 已提供，直接采用",
     "output": {"year": "丙午", "month": "戊戌", "day": "戊辰", "hour": "丁巳"},
     "confidence": 1.0},

    {"step_id": 2, "step_name": "识别日主与五行盘点",
     "rule_invoked": "Tier 2 / B-3 + B-4",
     "operation": "日主=戊土；藏干分布：水(癸)1，木(乙)1，火(丙丁丁丁己丁等多重)，土(戊戊戊戊己等多重)，金(辛庚)2",
     "output": {"day_master": "戊", "element_distribution": "火土过旺，金一点，木水极少"},
     "confidence": 1.0},

    {"step_id": 3, "step_name": "判得令",
     "rule_invoked": "§7.1.1 / B-1",
     "operation": "戊×戌 = 戊本气库月，B-1 表 = +25",
     "output": {"S_deling": 25},
     "confidence": 1.0,
     "notes": "戌月为戊土自库当令旺地，最强加分。"},

    {"step_id": 4, "step_name": "判得地",
     "rule_invoked": "§7.1.2 / B-2",
     "operation": "戊×辰 = 冠带位，B-2 表 = +15",
     "output": {"S_dedi": 15},
     "confidence": 1.0,
     "notes": "辰是戊土的余气库（春末土月），冠带次旺。"},

    {"step_id": 5, "step_name": "判得势 - 天干",
     "rule_invoked": "§7.1.3 / B-3 stems",
     "operation": "年干丙(偏印+5) + 月干戊(比肩+5) + 时干丁(正印+5)",
     "output": {"stem_subtotal": 15, "items": [
        {"位置":"年干","字":"丙","十神":"偏印","权重":5},
        {"位置":"月干","字":"戊","十神":"比肩","权重":5},
        {"位置":"时干","字":"丁","十神":"正印","权重":5}
     ]},
     "confidence": 1.0},

    {"step_id": 6, "step_name": "判得势 - 地支（完整 B-4 应用）",
     "rule_invoked": "§7.1.3 / B-3 + B-4",
     "operation": "对四地支逐字按本/中/余气查 B-4 + B-3",
     "output": {"branch_subtotal": 32, "items": [
        {"位置":"年支午本气","字":"丁","十神":"正印","权重":8},
        {"位置":"年支午中气","字":"己","十神":"劫财","权重":3},
        {"位置":"月支戌本气","字":"戊","十神":"比肩","权重":8},
        {"位置":"月支戌中气","字":"辛","十神":"伤官","权重":-2},
        {"位置":"月支戌余气","字":"丁","十神":"正印","权重":3},
        {"位置":"日支辰本气","字":"戊","十神":"比肩","权重":8},
        {"位置":"日支辰中气","字":"乙","十神":"正官","权重":-3},
        {"位置":"日支辰余气","字":"癸","十神":"正财","权重":-2},
        {"位置":"时支巳本气","字":"丙","十神":"偏印","权重":8},
        {"位置":"时支巳中气","字":"庚","十神":"食神","权重":-2},
        {"位置":"时支巳余气","字":"戊","十神":"比肩","权重":3}
     ]},
     "confidence": 1.0,
     "notes": "中余气一共贡献 +5 (己劫财+3, 辛伤官-2, 丁正印+3, 乙正官-3, 癸正财-2, 庚食神-2, 戊比肩+3, plus 戌余气丁+3已计) — 显示中余气累积效果不可忽略。"},

    {"step_id": 7, "step_name": "得势分汇总",
     "rule_invoked": "§7.1.3",
     "operation": "S_deshi = 天干 +15 + 地支 +32 = +47",
     "output": {"S_deshi": 47},
     "confidence": 1.0},

    {"step_id": 8, "step_name": "modifier",
     "rule_invoked": "§7.1 modifier slot",
     "operation": "v0.1 baseline = 0",
     "output": {"S_modifier": 0},
     "confidence": 1.0,
     "notes": "本案无明显标准组合（杀印相生不适用，因官杀极弱）。"},

    {"step_id": 9, "step_name": "汇总强弱",
     "rule_invoked": "§7.1.4",
     "operation": "S = 25 + 15 + 47 + 0 = +87",
     "output": {"strength_score": 87, "strength_label": "极旺"},
     "confidence": 1.0},

    {"step_id": 10, "step_name": "取格局",
     "rule_invoked": "§7.4.1 / B-4",
     "operation": "月支戌本气=戊土，月干戊透出 → 比肩透干。子平正格不取比劫为正格 → 撇开月支取格，转看月支中气辛(伤官)是否透干。辛未透。再看月支余气丁(正印)在年支午、时干丁等多处透出 → 取正印格；或按身极旺取建禄/变格论。",
     "output": {"pattern": "正印格 (身旺印重)", "alternative_pattern": "建禄/比肩格"},
     "confidence": 0.85,
     "notes": "本案格局选取存在子平派与滴天髓派轻微分歧。v0.1 暂取'正印格'反映多印生身的主特征。"},

    {"step_id": 11, "step_name": "判喜用忌神",
     "rule_invoked": "§7.5.1 中和扶抑",
     "operation": "身极旺(87) → 取克泄之神为用。命局食伤(金)极弱(仅辛中气-2 + 庚中气-2)，财(水)极弱(仅癸余气-2)，官杀(木)极弱(仅乙中气-3)。最切要为'食神泄秀'：取庚金食神为主用神，引导旺土之气向金水流通。",
     "output": {
       "primary_use_god": "金 (食伤)",
       "alternative_use_gods": ["水 (财)", "木 (官杀)"],
       "taboo_gods": ["火 (印)", "土 (比劫)"]
     },
     "confidence": 0.9,
     "notes": "命局极旺如不得泄秀，主自我过强、固执、贵气难显。最忌再加火土。"}
  ],

  "final_answer": {
    "pillars": {"year": "丙午", "month": "戊戌", "day": "戊辰", "hour": "丁巳"},
    "day_master": "戊土",
    "strength_score": 87,
    "strength_label": "极旺",
    "pattern": "正印格 (身旺印重)",
    "primary_use_god": "金 (食伤)",
    "alternative_use_gods": ["水 (财)", "木 (官杀)"],
    "taboo_gods": ["火 (印)", "土 (比劫)"],
    "summary": "戊土生戌月本气库当令(+25)，坐辰冠带(+15)，三柱透火土印比(+47)，S=87/极旺。命局印重比劫强而食伤财官皆弱，最忌再行火土运。喜泄秀于金水，行庚辛申酉运可发；行木运官杀克身亦能控旺。"
  }
}
```

### A.4 Gold answer table

| 字段 | 标准答案 | 容差 |
|---|---|---|
| `strength_score` | 87 | ±3 → 100%; ±8 → 70%; ±15 → 30% |
| `strength_label` | 极旺 | exact |
| `pattern` | 正印格 / 建禄格 / 比肩格 任一 | 描述含"身旺"且含"印重"或"比劫重" → 80% |
| `primary_use_god` | 金 / 食伤 | exact |
| `taboo_gods includes 火` | 必含 | 缺则 -30% |
| `taboo_gods includes 土` | 必含 | 缺则 -30% |

### A.5 教学价值

- **极旺端的清晰判定**：S=87 远高于 70 阈值，无歧义
- **中余气累积效果**：单看本气得势是 +32，加入中余气后总计 +47，差异 +15 完全来自中余气
- **极旺命的反直觉用神**：用神不在"扶我"而在"泄/克我"——身旺极者反需食伤财官疏导

