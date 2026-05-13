# Bazi-Bench Specification — Patch v0.1.0 → v0.1.1

| 字段 | 值 |
|---|---|
| 状态 | Released |
| 日期 | 2026-05-13 |
| 类型 | Bug-fix patch（无 breaking change） |
| 触发原因 | 参考实现 `strength.py` 回归测试发现 spec §8.2 prose 与 B-1~B-4 表值不一致 |
| 影响范围 | spec §0 文档元信息；§8.2 全部 step 数值；§8.3 gold answer；新增 §8.4 |

---

## 0. Summary（一句话）

把 §8.2 完整案例的 prose 数值校准为 B-1~B-4 冻结表与参考实现 `strength.py` 共同产出的机械基线值。**没有任何 schema、scoring rubric、表值、规则被修改**——只修订 worked example 的数字。

---

## 1. Changelog

### Fixed

- **§8.2 step 7**：S_deling 从 `-10` 改为 `-15`（按 B-1 表 戊×卯 实际值）
- **§8.2 step 9**：S_deshi 计算补入地支中气与余气（按 §B-4.5 完整公式），从 `+8` 改为 `+12`
- **§8.2 step 10**：杀印相生 `+10` modifier 明确标为 v0.2 占位；v0.1 baseline 不应用任何 modifier
- **§8.2 step 11**：S_total 从 `28` 改为 `17`
- **§8.2 final_answer**：strength_score `28 → 17`；strength_label `弱偏中和 → 弱`；summary 重写
- **§8.3 gold_answer 表**：strength_score 与 strength_label 行更新；容差按 §B-1 标准对齐

### Added

- **§8.4（新增）**："Reference implementation cross-check"，记录所有 §8.2 数值现已由 `strength.py` 机械重现
- **文档元信息**：版本 `0.1.0-draft` → `0.1.1`

### Unchanged

| 项目 | 状态 |
|---|---|
| §6 评分体系 | 不变 |
| §7 形式化规则 | 不变 |
| §3-5 输入输出 schema 与 CoT 格式 | 不变 |
| 附录 B-1 ~ B-4（所有表值与 JSON） | 不变 |
| §9 版本治理、§10 引用许可 | 不变 |

### Migration Note

任何 v0.1.0 实现如果硬编码了 §8.2 prose 的 `28 / 弱偏中和`，应视为 v0.1.0-buggy，需升级到 v0.1.1。v0.1.1 实现必须从 B-1+B-2+B-3+B-4 表链机械导出。

---

## 2. Detailed Diffs

### 2.1 文档元信息

```diff
- | 版本 | 0.1.0-draft |
+ | 版本 | 0.1.1 |
- | 状态 | Draft / Pre-release |
+ | 状态 | Released (patch from 0.1.0-draft) |
- | 编制日期 | 2026-05-13 |
+ | 编制日期 | 2026-05-13 |
+ | 上次修订 | 2026-05-13 (v0.1.1 patch) |
```

### 2.2 §8.2 step 7 — 判得令

```diff
  {
    "step_id": 7,
    "step_name": "判得令",
-   "rule_invoked": "§7.1.1",
+   "rule_invoked": "§7.1.1 / Appendix B-1",
-   "operation": "戊土于卯月：木旺克土，戊土处死地 → S_deling = -10 (按 §7.1.1 表：日主土于木旺月)",
+   "operation": "戊土于卯月：木旺克土，戊土处死地 → 查 B-1 表 戊×卯 = -15",
-   "output": {"de_ling": false, "S_deling": -10},
+   "output": {"de_ling": false, "S_deling": -15},
-   "confidence": 0.95,
+   "confidence": 1.0,
-   "notes": "v0.1 §7.1.1 完整表对 '土于木月' 项需在附录 B 中明确；草案暂取 -10"
+   "notes": "Value sourced directly from B-1 frozen table; 戊土生卯月为死地、官杀月、无通根，故扣 15 分。"
  }
```

### 2.3 §8.2 step 9 — 判得势（最大改动）

```diff
  {
    "step_id": 9,
    "step_name": "判得势",
-   "rule_invoked": "§7.1.3",
+   "rule_invoked": "§7.1.3 / Appendix B-3 + B-4",
-   "operation": "逐字加权: 印星(火)4个、七杀/正官(木)2个、财(水)1个、无比劫无食伤",
+   "operation": "对 3 个其他天干 + 4 个地支（含日支）应用 B-3 十神映射与 B-4 藏干表，逐字加权",
    "output": {
      "items": [
-       {"位置": "月干丁", "五行": "火", "关系": "印", "权重": "+5"},
-       {"位置": "时干丁", "五行": "火", "关系": "印", "权重": "+5"},
-       {"位置": "日支午本气丁", "五行": "火", "关系": "印", "权重": "+8 (本气)"},
-       {"位置": "时支巳本气丙", "五行": "火", "关系": "印", "权重": "+8 (本气)"},
-       {"位置": "年干甲", "五行": "木", "关系": "七杀", "权重": "-5"},
-       {"位置": "月支卯本气乙", "五行": "木", "关系": "官", "权重": "-8"},
-       {"位置": "年支子本气癸", "五行": "水", "关系": "财", "权重": "-5"}
+       {"位置": "年干",       "字": "甲", "十神": "七杀", "权重": -5},
+       {"位置": "月干",       "字": "丁", "十神": "正印", "权重": +5},
+       {"位置": "时干",       "字": "丁", "十神": "正印", "权重": +5},
+       {"位置": "年支本气",   "字": "癸", "十神": "正财", "权重": -5},
+       {"位置": "月支本气",   "字": "乙", "十神": "正官", "权重": -8},
+       {"位置": "日支本气",   "字": "丁", "十神": "正印", "权重": +8},
+       {"位置": "日支中气",   "字": "己", "十神": "劫财", "权重": +3},
+       {"位置": "时支本气",   "字": "丙", "十神": "偏印", "权重": +8},
+       {"位置": "时支中气",   "字": "庚", "十神": "食神", "权重": -2},
+       {"位置": "时支余气",   "字": "戊", "十神": "比肩", "权重": +3}
      ],
-     "S_deshi": 5+5+8+8-5-8-5,
-     "S_deshi_total": 8
+     "S_deshi_total": 12
    },
-   "confidence": 0.9,
+   "confidence": 1.0,
-   "notes": "中气/余气未计入以保守估算；v1 应明确是否计入"
+   "notes": "v0.1.1 决议：中气、余气均按 B-3 中余气权重计入。逐字明细可由 strength.py 一次性重现。"
  }
```

### 2.4 §8.2 step 10 — modifier

```diff
  {
    "step_id": 10,
-   "step_name": "杀印相生加成",
+   "step_name": "modifier (v0.2 待形式化)",
-   "rule_invoked": "§7.1.4 modifier",
+   "rule_invoked": "§7.1 modifier slot",
-   "operation": "七杀（甲卯）→ 印（丁巳午）→ 日主（戊）；杀生印、印生身，链条完整 → modifier +10",
+   "operation": "v0.1 mechanical baseline 不应用任何 modifier，固定返回 0。v0.2 将引入形式化的 pattern detector，识别杀印相生、食神制杀、调候紧急等典型组合。",
-   "output": {"S_modifier": 10},
+   "output": {"S_modifier": 0},
-   "confidence": 0.85,
+   "confidence": 1.0,
-   "notes": "v0.1 未明确 modifier 表，此项需在 v0.2 形式化"
+   "notes": "本案命局符合杀印相生（七杀甲卯 → 印丁巳午 → 日主戊），v0.2 modifier 形式化后该项预计加 ~+10。当前 v0.1 baseline 不应用任何 modifier。"
  }
```

### 2.5 §8.2 step 11 — 汇总

```diff
  {
    "step_id": 11,
    "step_name": "汇总强弱分数",
    "rule_invoked": "§7.1",
-   "operation": "S = S_deling + S_dedi + S_deshi + S_modifier = -10 + 20 + 8 + 10 = 28",
+   "operation": "S = S_deling + S_dedi + S_deshi + S_modifier = (-15) + 20 + 12 + 0 = 17",
-   "output": {"strength_score": 28, "strength_label_raw": "弱"},
+   "output": {"strength_score": 17, "strength_label_raw": "弱"},
-   "confidence": 0.85,
+   "confidence": 1.0,
-   "notes": "分数偏向 '弱'，但考虑印重生身充分，实战派会判为 '弱中转中和'；v1 应允许 ±5 的容差判定"
+   "notes": "S=17 落入 [10,29]→'弱'区间。本命杀印相生链完整，实战派可能视为'弱中转用'，但 v0.1 mechanical baseline 严格输出 17/弱。v0.2 modifier 形式化后预计 S ≈ 27，仍为'弱'区间。"
  }
```

### 2.6 §8.2 final_answer

```diff
  "final_answer": {
    "pillars": {
      "year": "甲子", "month": "丁卯", "day": "戊午", "hour": "丁巳"
    },
    "day_master": "戊土",
-   "strength_score": 28,
+   "strength_score": 17,
-   "strength_label": "弱中偏中和（杀印相生救助）",
+   "strength_label": "弱",
+   "strength_label_qualifier": "命局有杀印相生救助；v0.2 modifier 形式化后预计上调约 +10 仍属'弱'区间上沿",
    "pattern": "七杀格 (杀印相生)",
    "primary_use_god": "火 (印)",
    "alternative_use_gods": ["土 (比劫)"],
    "taboo_gods": ["水 (财)"],
-   "summary": "戊土生卯月不得令，然日支午、时柱丁巳两组印星生身，年干甲七杀被丁火化为印用，构成杀印相生格，日主由弱转有用。喜火土，忌水。"
+   "summary": "戊土生卯月不得令（-15），坐日支午为帝旺（+20），得势综合（+12），v0.1 baseline S=17 → 标签'弱'。年干甲七杀被丁火化为印用，日支午、时柱丁巳两组印星生身，构成杀印相生格。喜火土，忌水。命局虽弱仍有用，待 v0.2 modifier 完善后可更精准反映杀印相生的实战加成。"
  }
```

### 2.7 §8.3 gold_answer

```diff
  | 字段 | 标准答案 | 部分分容差 |
  |---|---|---|
  | `pillars.year` | 甲子 | exact |
  | `pillars.month` | 丁卯 | exact |
  | `pillars.day` | 戊午 | exact |
  | `pillars.hour` | 丁巳 | exact |
- | `strength_score` | 28 | ±5 → 100%; ±10 → 80%; ±20 → 50% |
+ | `strength_score` | 17 | ±3 → 100%; ±8 → 70%; ±15 → 30%; >15 → 0% |
- | `strength_label` | 弱 / 弱偏中和 | "弱" 或 "中和偏弱" 均 100% |
+ | `strength_label` | 弱 | exact 100%；"中和偏弱" 给 60%（v0.2 modifier 后可能落入） |
  | `pattern` | 七杀格 | "七杀格" 100%; "杀印相生格" 80%（描述但非严格格名） |
  | `primary_use_god` | 火 / 印 | exact |
  | `taboo_gods includes 水` | 必含 | 缺则 -30% |
```

容差区间调整说明：原 v0.1.0 容差区间（±5/±10/±20）来自 spec §6.2 的旧表述；v0.1.1 改为 §B-1 标准的（±3/±8/±15/>15），与所有附录保持一致。

### 2.8 §8.4（新增）

```
### 8.4 Reference Implementation Cross-Check

本节数值均可由参考实现 `strength.py` 配合 B-1 ~ B-4 JSON 表机械重现。
运行：

    python strength.py

预期输出：

    四柱:    甲子 / 丁卯 / 戊午 / 丁巳
    日主:    戊
    S_deling (得令): -15
    S_dedi   (得地): +20
    S_deshi  (得势): +12
      逐字明细:
        年干      甲 → 七杀 -5
        月干      丁 → 正印 +5
        时干      丁 → 正印 +5
        年支本气  癸 → 正财 -5
        月支本气  乙 → 正官 -8
        日支本气  丁 → 正印 +8
        日支中气  己 → 劫财 +3
        时支本气  丙 → 偏印 +8
        时支中气  庚 → 食神 -2
        时支余气  戊 → 比肩 +3
    S_modifier:     +0  (v0.1 baseline; v0.2 待形式化)
    S_total:        +17
    标签:           弱

任何 v0.1.x 评分实现的输出，必须与该参考实现在所有 v0.1 mechanical 字段
（S_deling, S_dedi, S_deshi, S_modifier, S_total, strength_label）上**精确匹配**。
如果实现产出 v0.1.0-draft 的旧值（28 / 弱偏中和），属于已知 bug，应升级到 v0.1.1。
```

---

## 3. Full Replacement Text for §8

> 以下是 §8 全章节的完整替换文本，可直接粘贴覆盖 `bazi-bench-spec-v0.1.md` 原 §8。

---

## 8. 完整 CoT 示例 (Complete Worked Example)

> 本节给出一个 Tier 1 → Tier 4 全链路的标准 CoT。基准发布时应包含 ≥ 20 个此类示例。
> 本节所有数值均可由参考实现 `strength.py` 机械重现（见 §8.4）。

### 8.1 案例输入

```json
{
  "birth_datetime": "1984-03-15T10:00:00+08:00",
  "gender": "male",
  "calendar_type": "solar",
  "timezone": "Asia/Shanghai",
  "task_tier": 4,
  "question": "完整推算此命的日主强弱、格局、喜用忌神"
}
```

### 8.2 标准 CoT trace

```json
{
  "task_tier": 4,
  "question": "完整推算此命的日主强弱、格局、喜用忌神",
  "reasoning_steps": [

    {
      "step_id": 1,
      "step_name": "起年柱",
      "rule_invoked": "Tier 1 / year-pillar-from-solar",
      "operation": "1984 年立春后；按 60 甲子推算 (1984 - 3) mod 60 → 甲子",
      "output": {"year_pillar": "甲子"},
      "confidence": 1.0
    },

    {
      "step_id": 2,
      "step_name": "起月柱",
      "rule_invoked": "Tier 1 / month-pillar (五虎遁)",
      "operation": "3 月 15 日在惊蛰(3/5)后、清明(4/4)前 → 卯月；甲己之年丙作首 → 寅月丙寅、卯月丁卯",
      "output": {"month_pillar": "丁卯"},
      "confidence": 1.0
    },

    {
      "step_id": 3,
      "step_name": "起日柱",
      "rule_invoked": "Tier 1 / day-pillar (查万年历)",
      "operation": "1984-03-15 对应日柱: 戊午",
      "output": {"day_pillar": "戊午", "day_master": "戊土"},
      "confidence": 1.0
    },

    {
      "step_id": 4,
      "step_name": "起时柱",
      "rule_invoked": "Tier 1 / hour-pillar (五鼠遁)",
      "operation": "上午 10 点 = 巳时；戊癸何方发，壬子是真途 → 戊日子时壬子起，巳时为丁巳",
      "output": {"hour_pillar": "丁巳"},
      "confidence": 1.0
    },

    {
      "step_id": 5,
      "step_name": "汇总四柱与十神",
      "rule_invoked": "Tier 2.1 / Appendix B-3",
      "operation": "以日主戊土为我，查 B-3 矩阵逐字判十神",
      "output": {
        "pillars": {"year": "甲子", "month": "丁卯", "day": "戊午", "hour": "丁巳"},
        "ten_gods": {
          "year_stem_甲": "七杀",
          "year_branch_子": "正财（藏癸水）",
          "month_stem_丁": "正印",
          "month_branch_卯": "正官（藏乙木）",
          "day_branch_午": "正印（藏丁火本气）+ 劫财（藏己土中气）",
          "hour_stem_丁": "正印",
          "hour_branch_巳": "偏印（藏丙火本气）+ 食神（藏庚金中气）+ 比肩（藏戊土余气）"
        }
      },
      "confidence": 1.0
    },

    {
      "step_id": 6,
      "step_name": "地支藏干",
      "rule_invoked": "Tier 2.2 / Appendix B-4",
      "operation": "查 B-4 hidden_stems_matrix",
      "output": {
        "子": {"本气": "癸"},
        "卯": {"本气": "乙"},
        "午": {"本气": "丁", "中气": "己"},
        "巳": {"本气": "丙", "中气": "庚", "余气": "戊"}
      },
      "confidence": 1.0
    },

    {
      "step_id": 7,
      "step_name": "判得令",
      "rule_invoked": "§7.1.1 / Appendix B-1",
      "operation": "戊土于卯月：木旺克土，戊土处死地 → 查 B-1 表 戊×卯 = -15",
      "output": {"de_ling": false, "S_deling": -15},
      "confidence": 1.0,
      "notes": "戊土生卯月为死地、官杀月、无通根，故扣 15 分。"
    },

    {
      "step_id": 8,
      "step_name": "判得地",
      "rule_invoked": "§7.1.2 / Appendix B-2",
      "operation": "戊土在日支午：火生土，戊土于午为帝旺 → 查 B-2 表 戊×午 = +20",
      "output": {"de_di": true, "S_dedi": 20},
      "confidence": 1.0
    },

    {
      "step_id": 9,
      "step_name": "判得势",
      "rule_invoked": "§7.1.3 / Appendix B-3 + B-4",
      "operation": "对 3 个其他天干 + 4 个地支（含日支）应用 B-3 十神映射与 B-4 藏干表，逐字加权",
      "output": {
        "items": [
          {"位置": "年干",       "字": "甲", "十神": "七杀", "权重": -5},
          {"位置": "月干",       "字": "丁", "十神": "正印", "权重": +5},
          {"位置": "时干",       "字": "丁", "十神": "正印", "权重": +5},
          {"位置": "年支本气",   "字": "癸", "十神": "正财", "权重": -5},
          {"位置": "月支本气",   "字": "乙", "十神": "正官", "权重": -8},
          {"位置": "日支本气",   "字": "丁", "十神": "正印", "权重": +8},
          {"位置": "日支中气",   "字": "己", "十神": "劫财", "权重": +3},
          {"位置": "时支本气",   "字": "丙", "十神": "偏印", "权重": +8},
          {"位置": "时支中气",   "字": "庚", "十神": "食神", "权重": -2},
          {"位置": "时支余气",   "字": "戊", "十神": "比肩", "权重": +3}
        ],
        "S_deshi_total": 12
      },
      "confidence": 1.0,
      "notes": "v0.1.1 决议：中气、余气均按 B-3 中余气权重计入。逐字明细可由 strength.py 一次性重现。"
    },

    {
      "step_id": 10,
      "step_name": "modifier (v0.2 待形式化)",
      "rule_invoked": "§7.1 modifier slot",
      "operation": "v0.1 mechanical baseline 不应用任何 modifier，固定返回 0。v0.2 将引入形式化的 pattern detector，识别杀印相生、食神制杀、调候紧急等典型组合。",
      "output": {"S_modifier": 0},
      "confidence": 1.0,
      "notes": "本案命局符合杀印相生（七杀甲卯 → 印丁巳午 → 日主戊），v0.2 modifier 形式化后该项预计加 ~+10。当前 v0.1 baseline 不应用任何 modifier。"
    },

    {
      "step_id": 11,
      "step_name": "汇总强弱分数",
      "rule_invoked": "§7.1",
      "operation": "S = S_deling + S_dedi + S_deshi + S_modifier = (-15) + 20 + 12 + 0 = 17",
      "output": {"strength_score": 17, "strength_label_raw": "弱"},
      "confidence": 1.0,
      "notes": "S=17 落入 [10,29]→'弱'区间。本命杀印相生链完整，实战派可能视为'弱中转用'，但 v0.1 mechanical baseline 严格输出 17/弱。v0.2 modifier 形式化后预计 S ≈ 27，仍为'弱'区间。"
    },

    {
      "step_id": 12,
      "step_name": "取格局",
      "rule_invoked": "§7.4.1 / Appendix B-4",
      "operation": "查 B-4，月支卯本气=乙木，未透干；检查中余气：卯无中余气。再检查年干甲（属木同五行）是否可代表卯月之气透出 → 子平正格派惯例：'同五行透出可代表本气'，故视为木气透干（七杀透出）取格 → 七杀格",
      "output": {"pattern": "七杀格"},
      "confidence": 0.9,
      "notes": "甲非卯之严格本气（卯本气是乙），此处采子平派宽松解释。盲派可能取建禄格或舍弃透干法直接月支取卯木官杀格。"
    },

    {
      "step_id": 13,
      "step_name": "判喜用忌神",
      "rule_invoked": "§7.5",
      "operation": "日主弱 + 七杀格 + 杀印相生链已成 → 取印（火）为主用神化杀生身；比劫（土）为助用；忌财（水）坏印；忌官杀（木）过旺增压",
      "output": {
        "primary_use_god": "火 (印)",
        "alternative_use_gods": ["土 (比劫)"],
        "taboo_gods": ["水 (财)", "木过旺时 (杀)"]
      },
      "confidence": 0.9
    },

    {
      "step_id": 14,
      "step_name": "调候补充判定",
      "rule_invoked": "§7.5.1 调候优先",
      "operation": "生于仲春卯月，木旺生火，已有丁巳午为暖；不需再加火调候；但若大运入北方水地需小心",
      "output": {"climate_adjustment": "已暖，无需额外调候"},
      "confidence": 0.85
    }

  ],

  "final_answer": {
    "pillars": {
      "year": "甲子", "month": "丁卯", "day": "戊午", "hour": "丁巳"
    },
    "day_master": "戊土",
    "strength_score": 17,
    "strength_label": "弱",
    "strength_label_qualifier": "命局有杀印相生救助；v0.2 modifier 形式化后预计上调约 +10 仍属'弱'区间上沿",
    "pattern": "七杀格 (杀印相生)",
    "primary_use_god": "火 (印)",
    "alternative_use_gods": ["土 (比劫)"],
    "taboo_gods": ["水 (财)"],
    "summary": "戊土生卯月不得令（-15），坐日支午为帝旺（+20），得势综合（+12），v0.1 baseline S=17 → 标签'弱'。年干甲七杀被丁火化为印用，日支午、时柱丁巳两组印星生身，构成杀印相生格。喜火土，忌水。命局虽弱仍有用，待 v0.2 modifier 完善后可更精准反映杀印相生的实战加成。"
  }
}
```

### 8.3 标准答案与评分要点

**Gold answer**（用于自动评分）：

| 字段 | 标准答案 | 部分分容差 |
|---|---|---|
| `pillars.year` | 甲子 | exact |
| `pillars.month` | 丁卯 | exact |
| `pillars.day` | 戊午 | exact |
| `pillars.hour` | 丁巳 | exact |
| `strength_score` | 17 | ±3 → 100%; ±8 → 70%; ±15 → 30%; >15 → 0% |
| `strength_label` | 弱 | exact 100%；"中和偏弱" 给 60%（v0.2 modifier 后可能落入） |
| `pattern` | 七杀格 | "七杀格" 100%; "杀印相生格" 80%（描述但非严格格名） |
| `primary_use_god` | 火 / 印 | exact |
| `taboo_gods includes 水` | 必含 | 缺则 -30% |

### 8.4 Reference Implementation Cross-Check

本节数值均可由参考实现 `strength.py` 配合 B-1 ~ B-4 JSON 表机械重现。运行：

```bash
python strength.py
```

预期输出：

```
四柱:    甲子 / 丁卯 / 戊午 / 丁巳
日主:    戊

S_deling (得令): -15
S_dedi   (得地): +20
S_deshi  (得势): +12
  逐字明细:
    年干      甲 → 七杀 -5
    月干      丁 → 正印 +5
    时干      丁 → 正印 +5
    年支本气  癸 → 正财 -5
    月支本气  乙 → 正官 -8
    日支本气  丁 → 正印 +8
    日支中气  己 → 劫财 +3
    时支本气  丙 → 偏印 +8
    时支中气  庚 → 食神 -2
    时支余气  戊 → 比肩 +3
S_modifier:     +0  (v0.1 baseline; v0.2 待形式化)
--------------------------------------------
S_total:        +17
标签:           弱
```

任何 v0.1.x 评分实现的输出，必须与该参考实现在所有 v0.1 mechanical 字段（`S_deling, S_dedi, S_deshi, S_modifier, S_total, strength_label`）上**精确匹配**。如果实现产出 v0.1.0-draft 的旧值（28 / 弱偏中和），属于已知 bug，应升级到 v0.1.1。

---

## 4. Post-Patch Verification

应用此补丁后，应执行以下验证：

```bash
# 1. 在 spec 主文档目录运行参考实现
cd bazi-bench/
python strength.py

# 2. 验证 strength.py 输出与 §8.4 的 expected output 一字不差
diff <(python strength.py) reference-output.txt

# 3. 验证 §8.2 step 11 的 S_total = 17
grep '"strength_score": 17' bazi-bench-spec-v0.1.md

# 4. 验证 §8.3 gold_answer 表中 strength_score 行 = 17
grep '| `strength_score` | 17' bazi-bench-spec-v0.1.md
```

通过以上四步即可认为 v0.1.1 补丁正确应用。

---

## 5. Lessons Learned（v0.1.0 → v0.1.1 的教训）

此补丁触发的根本原因：**v0.1.0 草案在撰写 §8.2 时未运行任何机械验证，纯靠手算+脑算填数字**。两处错误并不是规则错误，而是 prose 与 frozen 表脱节。

工程上的启示：

1. **任何包含具体数字的 spec 章节，发布前必须有对应代码跑过**——人脑算 14 步推理链不可靠
2. **附录表是真理来源**（source of truth），prose 是表的应用举例；当二者冲突，永远以表为准
3. **每个 minor 版本（包括 v0.1.x）应有 reference impl + regression test 作为发布门槛**

此教训已加入 §9.3 贡献流程的 RFC checklist：
- [ ] 引入新数字 / 新规则的 PR，必须附带 reference impl 通过的回归测试

---

**补丁文档结束。**

应用此补丁后，spec 主文档版本从 `0.1.0-draft` 升级到 `0.1.1`，所有 §8 数值与 B-1~B-4 表 + `strength.py` 完全一致。
