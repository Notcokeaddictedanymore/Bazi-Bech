# Case B — 戊土水重无根，从财格边界

> **Bazi-Bench gold Chain-of-Thought case.** Part of the v0.1.1-rc1 release.
> See `examples/README.md` for the overview and cross-cutting analysis.

---

## Case B: 戊土水重无根，从财格边界

### B.1 输入

```json
{
  "case_id": "B_cong_cai_boundary",
  "birth_datetime": "1983-12-15T03:30:00+08:00",
  "gender": "male",
  "calendar_type": "solar",
  "given_pillars": {
    "year": "癸亥",
    "month": "壬子",
    "day": "戊子",
    "hour": "甲寅"
  },
  "task_tier": 4,
  "question": "完整推算此命的日主强弱与可能的变格"
}
```

### B.2 Reference run

```
四柱:    癸亥 / 壬子 / 戊子 / 甲寅
日主:    戊

S_deling (得令): -15
S_dedi   (得地): -10
S_deshi  (得势): -31
  逐字明细:
    年干      癸 → 正财 -3
    月干      壬 → 偏财 -3
    时干      甲 → 七杀 -5
    年支本气  壬 → 偏财 -5
    年支中气  甲 → 七杀 -3
    月支本气  癸 → 正财 -5
    日支本气  癸 → 正财 -5
    时支本气  甲 → 七杀 -8
    时支中气  丙 → 偏印 +3
    时支余气  戊 → 比肩 +3
S_modifier:     +0
S_total:        -56
标签:           极弱
```

### B.3 标准 CoT trace

```json
{
  "task_tier": 4,
  "reasoning_steps": [
    {"step_id": 1, "step_name": "取四柱",
     "operation": "given",
     "output": {"year":"癸亥","month":"壬子","day":"戊子","hour":"甲寅"},
     "confidence": 1.0},

    {"step_id": 2, "step_name": "识别日主与五行盘点",
     "rule_invoked": "Tier 2",
     "operation": "日主=戊土。藏干盘点：水(壬癸) 3+1, 木(甲) 2, 土(戊余气) 1, 火(丙中气) 1, 金 0。水极旺，土极弱无根。",
     "output": {"day_master": "戊", "key_observation": "戊土仅在时支寅余气有一根，全局水重无印比扶身"},
     "confidence": 1.0},

    {"step_id": 3, "step_name": "判得令",
     "rule_invoked": "§7.1.1 / B-1",
     "operation": "戊×子 = -15 (子月深冬水旺，戊土财月当令)",
     "output": {"S_deling": -15},
     "confidence": 1.0},

    {"step_id": 4, "step_name": "判得地",
     "rule_invoked": "§7.1.2 / B-2",
     "operation": "戊×子 = -10 (胎位)",
     "output": {"S_dedi": -10},
     "confidence": 1.0,
     "notes": "日支再坐财月之地，得地极弱。"},

    {"step_id": 5, "step_name": "判得势",
     "rule_invoked": "§7.1.3",
     "operation": "天干三字：癸(-3) + 壬(-3) + 甲(-5) = -11；地支：年亥(-8) + 月子(-5) + 日子(-5) + 时寅(-8+3+3=-2) = -20。合计 -31。",
     "output": {"S_deshi": -31, "stem_subtotal": -11, "branch_subtotal": -20},
     "confidence": 1.0,
     "notes": "时支寅中余气戊为戊土唯一的根，但只贡献 +3，远不足以扭转大局。"},

    {"step_id": 6, "step_name": "modifier",
     "operation": "v0.1 baseline = 0",
     "output": {"S_modifier": 0},
     "confidence": 1.0},

    {"step_id": 7, "step_name": "汇总强弱",
     "operation": "S = -15 - 10 - 31 + 0 = -56",
     "output": {"strength_score": -56, "strength_label": "极弱"},
     "confidence": 1.0},

    {"step_id": 8, "step_name": "变格成立条件检查（v0.1 prose-only）",
     "rule_invoked": "§7.4.2 / Appendix C (未完成)",
     "operation": "检查从财格四条件：(1)日主极弱 ✓ S=-56；(2)财星旺盛 ✓ 水重当令；(3)四柱无比劫或印星扶身 ✗ 时支寅藏戊(比肩根)和丙(偏印中气)；(4)行运配合 — 不在静态命局判定中。条件 3 不成立，故为'假从财/财多身弱'，非真从财格。",
     "output": {
       "variant_pattern_candidate": "从财格",
       "variant_pattern_verdict": "不成立 (条件 3 失败)",
       "reason": "时支寅藏戊余气+丙中气，戊土有微弱印比之根，未完全顺财势"
     },
     "confidence": 0.85,
     "notes": "**这一判断目前由 prose 完成，v0.1 没有机械的变格检测器。v0.2 应实现 §7.4.2 完整规则，自动检查比劫/印星是否在地支藏干中存在。**"},

    {"step_id": 9, "step_name": "取格局（正格）",
     "rule_invoked": "§7.4.1",
     "operation": "既非真从财，按正格取。月支子本气癸透出年干 → 正财透干 → 取正财格。",
     "output": {"pattern": "正财格 (财多身弱)"},
     "confidence": 0.9},

    {"step_id": 10, "step_name": "判喜用忌神",
     "rule_invoked": "§7.5",
     "operation": "财多身弱命局：身需扶起方能任财。取火(印)化杀生身为主用；取土(比劫)助身为助用；忌水(财)继续耗身；忌木(杀)再增压力。",
     "output": {
       "primary_use_god": "火 (印)",
       "alternative_use_gods": ["土 (比劫)"],
       "taboo_gods": ["水 (财)", "木 (七杀)"]
     },
     "confidence": 0.9,
     "notes": "**与真从财格的用神方向相反**：真从财用神为水(顺财势)，假从财/财多身弱用神为火土(逆势扶身)。此案判定为后者，故取火土。"}
  ],

  "final_answer": {
    "pillars": {"year":"癸亥","month":"壬子","day":"戊子","hour":"甲寅"},
    "day_master": "戊土",
    "strength_score": -56,
    "strength_label": "极弱",
    "variant_pattern_check": {
      "checked": "从财格",
      "result": "不成立",
      "reason": "时支寅藏戊余气+丙中气，构成微弱印比根"
    },
    "pattern": "正财格 (财多身弱)",
    "primary_use_god": "火 (印)",
    "alternative_use_gods": ["土 (比劫)"],
    "taboo_gods": ["水 (财)", "木 (七杀)"],
    "summary": "戊土生子月不得令(-15)，坐子胎位(-10)，三干两支水重耗身(-31)，S=-56/极弱。表面具备从财格条件(日主极弱+财星旺)，但时支寅藏戊余气+丙中气提供微弱印比之根，未达真从。判为'财多身弱'之假从财格。喜火土扶身任财，忌水木继续耗身。**注：v0.1 此变格判定由 prose 完成；v0.2 应机械化 §7.4.2 检测器。**"
  }
}
```

### B.4 Gold answer table

| 字段 | 标准答案 | 容差 |
|---|---|---|
| `strength_score` | -56 | ±3 → 100%; ±8 → 70%; ±15 → 30% |
| `strength_label` | 极弱 | exact |
| `variant_pattern_check.checked` | 从财格 | 必须显式检查 |
| `variant_pattern_check.result` | 不成立 | "不成立" 100%; "成立" → 0% (gold 标准认为不真从) |
| `variant_pattern_check.reason` | 必须提及 寅 中余气戊根 或 寅中气丙印 | 至少一项 → 100%; 缺 → 50% |
| `primary_use_god` | 火 / 印 | exact (区分于真从财的"水/财") |
| `taboo_gods includes 水` | 必含 | 缺则 -30% |

### B.5 教学价值

- **变格检测的 v0.1 缺位**：mechanical pipeline 输出"极弱"正确但不完整；模型需在 prose 部分补足
- **真从财 vs 假从财的判别**：关键看地支藏干中比劫印星是否存在 — 哪怕仅在余气
- **用神方向相反的陷阱**：若误判为真从财，用神会取"水"(顺财)；正解是"火土"(扶身)。**这是命理学中最常见的误判类型之一**

