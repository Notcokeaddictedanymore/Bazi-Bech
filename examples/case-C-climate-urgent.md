# Case C — 庚金生子月，火寒调候紧急

> **Bazi-Bench gold Chain-of-Thought case.** Part of the v0.1.1-rc1 release.
> See `examples/README.md` for the overview and cross-cutting analysis.

---

## Case C: 庚金生子月，火寒调候紧急

### C.1 输入

```json
{
  "case_id": "C_metal_water_cold_urgent",
  "birth_datetime": "1988-12-22T13:00:00+08:00",
  "gender": "female",
  "calendar_type": "solar",
  "given_pillars": {
    "year": "戊申",
    "month": "甲子",
    "day": "庚子",
    "hour": "丁丑"
  },
  "task_tier": 4,
  "question": "完整推算此命，特别关注调候用神"
}
```

### C.2 Reference run

```
四柱:    戊申 / 甲子 / 庚子 / 丁丑
日主:    庚

S_deling (得令): -15
S_dedi   (得地): -10
S_deshi  (得势): +5
  逐字明细:
    年干      戊 → 偏印 +5
    月干      甲 → 偏财 -3
    时干      丁 → 正官 -5
    年支本气  庚 → 比肩 +8
    年支中气  壬 → 食神 -2
    年支余气  戊 → 偏印 +3
    月支本气  癸 → 伤官 -5
    日支本气  癸 → 伤官 -5
    时支本气  己 → 正印 +8
    时支中气  癸 → 伤官 -2
    时支余气  辛 → 劫财 +3
S_modifier:     +0
S_total:        -20
标签:           极弱
```

### C.3 标准 CoT trace

```json
{
  "task_tier": 4,
  "reasoning_steps": [
    {"step_id": 1, "step_name": "取四柱",
     "output": {"year":"戊申","month":"甲子","day":"庚子","hour":"丁丑"},
     "confidence": 1.0},

    {"step_id": 2, "step_name": "识别日主与季节",
     "rule_invoked": "Tier 2",
     "operation": "日主=庚金，生于子月深冬。寒水当令，金寒水冷，水重金沉。火极弱（仅时干丁透干无根）。",
     "output": {"day_master": "庚", "season": "深冬", "climate_warning": "寒湿过盛，调候紧急"},
     "confidence": 1.0},

    {"step_id": 3, "step_name": "判得令",
     "operation": "庚×子 = -15 (B-1)",
     "output": {"S_deling": -15},
     "confidence": 1.0},

    {"step_id": 4, "step_name": "判得地",
     "operation": "庚×子 = -10 (B-2, 死位)",
     "output": {"S_dedi": -10},
     "confidence": 1.0},

    {"step_id": 5, "step_name": "判得势",
     "operation": "天干 +5-3-5 = -3；地支 +9-5-5+9 = +8。合计 +5。",
     "output": {"S_deshi": 5, "stem_subtotal": -3, "branch_subtotal": 8},
     "confidence": 1.0,
     "notes": "年支申(本气庚禄+8, 中气壬-2, 余气戊+3 = +9) 与 时支丑(本气己印+8, 中气癸伤-2, 余气辛劫+3 = +9) 给庚金以印禄之根，得势分由极负转为微正。"},

    {"step_id": 6, "step_name": "modifier",
     "operation": "v0.1 baseline = 0",
     "output": {"S_modifier": 0},
     "confidence": 1.0,
     "notes": "本案有典型'调候紧急 + 用神火'结构，v0.2 应加入调候 modifier (预计 -5 ~ -10 反映寒局未解的失衡)。"},

    {"step_id": 7, "step_name": "汇总强弱",
     "operation": "S = -15 - 10 + 5 + 0 = -20",
     "output": {"strength_score": -20, "strength_label": "极弱"},
     "confidence": 1.0,
     "notes": "S=-20 落在极弱 (<10) 区间末梢，接近极弱与弱的边界(-19→-20 即跨入极弱)。"},

    {"step_id": 8, "step_name": "调候紧急判定（v0.1 prose-only）",
     "rule_invoked": "§7.5.1 调候优先 (未完全形式化)",
     "operation": "金水伤官命局 + 子月生 + 火极弱 → 调候紧急。必须取火暖局。命局丁正官透时干，是天然的调候用神；但丁只有一字且坐丑(湿土)上，火力薄弱。",
     "output": {
       "climate_urgency": "high",
       "climate_use_god": "丁火 (正官 + 调候双职)",
       "climate_strength": "弱 (一字透干无强根)"
     },
     "confidence": 0.95,
     "notes": "**调候判定目前由 prose 完成。v0.2 应实现 §7.5.1 的形式化调候规则：(寒月 + 火极弱) → 强制取火为主用神，覆盖中和扶抑的结论。**"},

    {"step_id": 9, "step_name": "取格局",
     "rule_invoked": "§7.4.1",
     "operation": "月支子本气癸透出日支午... no wait, 月支子本气是癸水，未在天干透出。检查中气余气：子只藏本气，无中余。月支本气不透则可取月支与日干关系：庚金生子，子为伤官 → 伤官格。",
     "output": {"pattern": "伤官格 (金水伤官)"},
     "confidence": 0.9},

    {"step_id": 10, "step_name": "判喜用忌神（调候压倒中和扶抑）",
     "rule_invoked": "§7.5.1 调候优先",
     "operation": "正常中和扶抑（身极弱）应取土(印)助身。但金水伤官生冬月调候紧急，必须取火。最终用神排序：(1)主用：丁火(调候+正官)；(2)助用：戊己土(印生身+培火土制水)；(3)忌：水(继续寒湿)、木(生水耗火)。",
     "output": {
       "primary_use_god": "丁火 (调候核心)",
       "alternative_use_gods": ["土 (印生身 + 制水)"],
       "taboo_gods": ["水 (伤官泛滥)", "木 (生水耗火)"],
       "use_god_priority_note": "本案调候优先级 > 中和扶抑优先级"
     },
     "confidence": 0.9}
  ],

  "final_answer": {
    "pillars": {"year":"戊申","month":"甲子","day":"庚子","hour":"丁丑"},
    "day_master": "庚金",
    "strength_score": -20,
    "strength_label": "极弱",
    "climate_assessment": {
      "urgency": "high",
      "core_use_god": "丁火",
      "explanation": "庚金生子月，金寒水冷，火气仅一字透干，调候紧急"
    },
    "pattern": "伤官格 (金水伤官)",
    "primary_use_god": "丁火 (调候+正官)",
    "alternative_use_gods": ["土 (印生身)"],
    "taboo_gods": ["水", "木"],
    "summary": "庚金生子月失令(-15)，坐子死位(-10)，年支申禄+时支丑印库给予一定支撑(+5)，S=-20/极弱。命格金水伤官，调候紧急压倒一切：必取丁火为主用神，丁是命中唯一暖局之神且兼任正官。喜火土暖燥，忌水木寒湿。**调候判定由 prose 完成；v0.2 应形式化 §7.5.1 调候规则。**"
  }
}
```

### C.4 Gold answer table

| 字段 | 标准答案 | 容差 |
|---|---|---|
| `strength_score` | -20 | ±3 → 100%; ±8 → 70%; ±15 → 30% |
| `strength_label` | 极弱 | exact |
| `climate_assessment.urgency` | high | exact |
| `climate_assessment.core_use_god` | 丁火 / 火 | exact |
| `pattern` | 伤官格 / 金水伤官 | 任一 100% |
| `primary_use_god` | 丁火 / 火 / 调候火 | exact (区分于"土印"——若取土印为主用神视为未识别调候 → -50%) |
| `taboo_gods includes 水` | 必含 | 缺则 -30% |
| `taboo_gods includes 木` | 必含 | 缺则 -30% |

### C.5 教学价值

- **调候压倒中和扶抑**：正常身极弱应取印比扶身，但金水伤官生冬月，调候紧急必须先取火
- **v0.1 限制暴露**：模型必须在 prose 中识别"金水伤官+冬月+火弱"组合并切换用神逻辑——这是 v0.2 调候 modifier 需要机械化的核心
- **用神优先级冲突**：如果纯按"身弱取印比"机械应用，得到错误用神"土"；正解需要诊断调候并覆盖默认逻辑

