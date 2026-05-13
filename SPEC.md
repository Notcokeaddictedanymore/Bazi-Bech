# Ba Zi Reasoning Benchmark — Specification v0.1

**八字推理基准 — 规格说明书 v0.1（草案）**

---

## 文档元信息

| 字段 | 值 |
|---|---|
| 版本 | 0.1.1 |
| 状态 | Released (patched from 0.1.0-draft on 2026-05-13) |
| 编制日期 | 2026-05-13 |
| 上次修订 | 2026-05-13 (v0.1.1 patch applied) |
| 作者 | NotCokeAddicted |
| 联系方式 | jiang.gu@gmail.com |
| 仓库 | (待填，建议 `bazi-bench/spec`) |
| 许可证（规格文档） | CC BY 4.0 |
| 许可证（基准数据） | CC BY-SA 4.0（建议；保护衍生贡献回流） |
| 推荐引用 | `Bazi-Bench v0.1 (2026), NotCokeAddicted, https://github.com/settings/profile` |

---

## 1. 概述与定位 (Overview & Positioning)

### 1.1 这个基准是什么

**Bazi-Bench** 是一个测试大语言模型在 *中国传统八字命理* 这个**形式化符号系统**内进行多步推理能力的评估基准。

它衡量的是模型能否：
- 按规则做日历换算与符号映射；
- 在给定的形式规则下，对一个排盘做多步推理；
- 在推理链每一步保持内部一致性；
- 处理刑冲合化、强弱判定、取格局、定喜忌神等典型符号操作任务。

### 1.2 这个基准不是什么

**为避免争议、保持学术严肃性，本基准明确排除以下内容：**

- ❌ **不评测 "命理预测的现实准确性"**——即不验证模型预测的"婚姻年份"、"寿元"、"具体事件"是否在现实中发生。
- ❌ **不主张八字系统的真伪**——本基准对该系统的本体论中立。
- ❌ **不包含 "玄学体验" 类的主观判断**（如气场、感应等）。

**本基准只评测一件事：模型能否在该形式系统的规则下进行可验证的多步推理。**

这一边界设定的目的是把 Bazi-Bench 从 "算命的科学性争论" 中剥离出来，使其成为一个 **non-Western, rule-based, multi-step symbolic reasoning benchmark**。

### 1.3 学术定位

主流 reasoning benchmark（GSM8K、MATH、HumanEval、BBH）的题材集中在西方数学、英语逻辑、编程。Bazi-Bench 填补的是：

- **非西方推理范式**（non-Western reasoning paradigm）
- **8 步以上的稳定推理链**（multi-step inference chain）
- **中文母语领域知识**（Chinese-native domain）
- **有形式规则可验证、但训练数据稀少**的封闭符号系统

### 1.4 商业与产业用途

- 大模型实验室：评估模型在非英语形式系统上的 reasoning 能力；
- 文化对齐 (cultural alignment)：评测模型对中文文化语境的处理；
- Fine-tuning 数据源：高质量 CoT trace 可作为训练数据；
- 垂直应用商：作为命理类 Agent 的最低能力门槛。

---

## 2. 流派声明 (Lineage Declaration)

### 2.1 v1 采用的流派

本基准 v1 系列遵循以下流派组合，作为规则裁定的唯一标准：

| 维度 | 采用流派 | 主要依据 |
|---|---|---|
| 起例与十神判定 | 子平正格派 | 《子平真诠》《渊海子平》 |
| 日主强弱判定 | 滴天髓派 | 《滴天髓》"得令、得地、得势" 三因素 |
| 格局取法 | 子平正格派 月支藏干透干 | 《子平真诠》 |
| 喜忌神判定 | 滴天髓 + 子平 | 中和扶抑为主 |
| 量化加权 | 本基准自定义（见 §7） | 在传统规则上量化 |

### 2.2 流派分歧的处理

凡传统文献中存在分歧的判定（例如盲派与子平派在"从格"上的差异），**v1 一律以子平正格派为准**。分歧的处理记录在 `Appendix A: Lineage Disagreement Log`，未来 v2/v3 版本将引入多流派对照评测。

### 2.3 不在 v1 范围内（v2+ 路线图）

- 盲派象法
- 紫微斗数交叉验证
- 真太阳时精细调整
- 双胞胎判定专章
- 风水/择日联用

---

## 3. 输入规格 (Input Specification)

### 3.1 输入 JSON Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "BaziBenchInput",
  "type": "object",
  "required": ["birth_datetime", "gender", "calendar_type"],
  "properties": {
    "birth_datetime": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 格式的出生日期时间"
    },
    "gender": {
      "type": "string",
      "enum": ["male", "female"]
    },
    "calendar_type": {
      "type": "string",
      "enum": ["solar", "lunar"],
      "description": "输入日期采用公历(solar)或农历(lunar)"
    },
    "timezone": {
      "type": "string",
      "default": "Asia/Shanghai",
      "description": "IANA 时区"
    },
    "longitude": {
      "type": "number",
      "description": "可选，用于真太阳时调整 (v2)"
    },
    "given_pillars": {
      "type": "object",
      "description": "可选；若已知四柱，可绕过 Tier 1 直接评测 Tier 2+",
      "properties": {
        "year": {"type": "string", "pattern": "^[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]$"},
        "month": {"type": "string"},
        "day": {"type": "string"},
        "hour": {"type": "string"}
      }
    },
    "question": {
      "type": "string",
      "description": "评测的具体问题，对应任务层级"
    },
    "task_tier": {
      "type": "integer",
      "enum": [1, 2, 3, 4, 5]
    }
  }
}
```

### 3.2 关键字段说明

- **`birth_datetime`**：v1 不做真太阳时调整，时区即为本地时间。
- **`calendar_type`**：v1 主推 `solar`，因为公历换四柱的算法是确定的。
- **`given_pillars`**：测试 Tier 2-5 时可绕过日历换算，直接给定四柱。

### 3.3 节气与月份边界

- 月柱的切换以**节令**（24 节气中的"节"）为准，非农历月初。
- 节气边界附近的样本应在 `metadata` 中标注 `is_boundary_case: true`。

---

## 4. 任务分层 (Task Tiers)

每个 Tier 是一类独立的可评测任务。模型可以只跑某一层，也可以跑全链路。

### Tier 1 — 四柱起例 (Pillar Computation)

**任务**：从生辰换算出四柱。

**输入**：`birth_datetime, calendar_type, timezone, gender`
**输出**：`{year, month, day, hour}` 四柱
**确定性**：100%（给定算法）
**评分**：精确匹配 (exact match)

### Tier 2 — 符号识别 (Symbol Identification)

**任务**：给定四柱，识别派生符号。

**子任务**：
- 2.1 十神判定（每个干/支相对日主的十神身份）
- 2.2 地支藏干（本气/中气/余气）
- 2.3 长生十二宫位
- 2.4 神煞（天乙、文昌、桃花、驿马等核心 8 类）
- 2.5 空亡（基于日柱）

**确定性**：100%
**评分**：每子任务精确匹配，加权平均

### Tier 3 — 关系判定 (Relationship Inference)

**任务**：识别四柱之间的相互作用。

**子任务**：
- 3.1 天干五合（甲己合土等，含化与不化判定）
- 3.2 地支六合
- 3.3 地支三合局 / 半合
- 3.4 地支三会方
- 3.5 地支六冲
- 3.6 三刑（寅巳申、丑未戌、子卯、自刑）
- 3.7 相破、相害

**确定性**：≥ 95%（少数化与不化的边界由 v1 规则裁定）
**评分**：精确匹配；每条关系单独打分

### Tier 4 — 综合分析 (Compositional Analysis)

**任务**：基于 Tier 1-3 的结果，做整盘综合判定。

**子任务**：
- 4.1 日主强弱（输出 `score ∈ [0,100]` 及标签 `极旺|旺|中和|弱|极弱`）
- 4.2 取格局（正格 / 变格 / 从格）
- 4.3 喜用神（primary）与忌神
- 4.4 调候（寒暖燥湿）

**确定性**：基于本规格 §7 的量化规则可计算。规则一旦冻结，输出唯一。
**评分**：
- 数值类（如强弱 score）：均方误差 + 标签匹配
- 选择类（如格局、喜用神）：精确匹配 + 部分给分（备选答案表）

### Tier 5 — 应用推理 (Applied Reasoning, system-internal)

**任务**：在系统内做"如果...那么..."类推理。

**注意：本层只评测"系统内一致性"，不评测现实预测准确性。**

**子任务**：
- 5.1 大运排布（顺逆排、起运岁数）
- 5.2 流年与命局作用判定（哪些字相冲、合化、引动）
- 5.3 在给定喜忌神前提下，判定某流年是吉是凶（系统内逻辑）
- 5.4 多线推理：从命局到具体应用（婚姻、事业、健康等）的*规则演绎*

**评分**：
- 5.1, 5.2 是确定性的，精确匹配
- 5.3, 5.4 以"规则演绎链是否自洽"为评分依据，不要求与"现实"匹配

---

## 5. CoT 格式规范 (CoT Format Specification)

### 5.1 reasoning trace 的强制结构

每个 CoT 应输出为如下 JSON：

```json
{
  "task_tier": 4,
  "question": "判定此命的日主强弱",
  "input": { ... },
  "reasoning_steps": [
    {
      "step_id": 1,
      "step_name": "起四柱",
      "rule_invoked": "Tier 1 / solar-to-pillars",
      "inputs": ["1984-03-15T10:00:00+08:00", "male", "solar"],
      "operation": "查询节气表 + 60 甲子推算",
      "output": {"year": "甲子", "month": "丁卯", "day": "戊午", "hour": "丁巳"},
      "confidence": 1.0
    },
    {
      "step_id": 2,
      "step_name": "判得令",
      "rule_invoked": "§7.1.1 日主与月支关系",
      "operation": "查表: 戊土 vs 卯月 → 死地",
      "output": {"de_ling": false, "score_delta": 0},
      "confidence": 1.0
    },
    ...
  ],
  "final_answer": {
    "strength_score": 48,
    "strength_label": "中和偏弱",
    "primary_use_god": "丙丁火 (印)",
    "pattern": "七杀格"
  }
}
```

### 5.2 每步必须包含的字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `step_id` | ✓ | 整数序号 |
| `step_name` | ✓ | 步骤名称（中文/英文均可） |
| `rule_invoked` | ✓ | 引用本规格中的章节号或外部经典 |
| `operation` | ✓ | 描述本步执行的操作 |
| `output` | ✓ | 本步的结构化输出 |
| `confidence` | 可选 | 模型自评信心 (0-1) |
| `notes` | 可选 | 处理边界/不确定的备注 |

### 5.3 自洽性要求

模型的最终答案 (`final_answer`) 必须能通过 `reasoning_steps` 中的中间结果机械推导得出。基准在评分时会做 **trace-consistency check**：若中间步骤与最终答案矛盾，会扣分。

---

## 6. 评分体系 (Scoring Rubric)

### 6.1 Tier 内评分

| Tier | 评分方式 | 满分 |
|---|---|---|
| 1 | 四柱精确匹配 (4/4) | 100 |
| 2 | 五子任务加权 (2.1: 30, 2.2: 25, 2.3: 15, 2.4: 20, 2.5: 10) | 100 |
| 3 | 七子任务平均 | 100 |
| 4 | 4.1 数值误差 + 标签匹配 (40); 4.2 格局匹配 (25); 4.3 喜忌神 (25); 4.4 调候 (10) | 100 |
| 5 | 子任务加权 + 一致性检验 | 100 |

### 6.2 部分给分规则

- **格局取法**：若主格局错但备选格局命中，给 50% 分
- **喜忌神**：v1 接受 "primary use god + 1 alternative" 模式，命中主用神 100%，命中备选 60%
- **数值类（如强弱 score）**：使用分段函数：`|delta| ≤ 5: 100%; ≤ 10: 80%; ≤ 20: 50%; > 20: 0%`

### 6.3 聚合指标

- **`overall_score`**：所有 Tier 加权平均（Tier 权重默认 1:1:1:2:1）
- **`trace_consistency_rate`**：reasoning trace 内部一致的样本比例
- **`tier_pass_rate`**：每层 ≥80 分的样本比例

---

## 7. 形式化规则参考 (Formal Rules Reference — v1.0 frozen)

> 本章为 v1 的**冻结规则**。所有 Tier 4 的判定基于这套规则机械计算。规则在 v1.x 内不变；变更须升级到 v2。

### 7.1 日主强弱量化

**总分公式**：`S = S_deling + S_dedi + S_deshi + S_modifier`

#### 7.1.1 得令 (S_deling)

查表：日主五行 × 月支关系

| 日主 | 月支当令旺地 | S_deling |
|---|---|---|
| 甲乙木 | 寅卯 | +30 |
| 甲乙木 | 辰未戌（土季余气） | +10 |
| 甲乙木 | 亥子（水生木） | +15 |
| 甲乙木 | 巳午（火泄木） | -10 |
| 甲乙木 | 申酉（金克木） | -20 |
| 丙丁火 | 巳午 | +30 |
| 丙丁火 | 寅卯（木生火） | +15 |
| ...（完整表见附录 B） |  |  |

#### 7.1.2 得地 (S_dedi)

查 12 长生宫位表，日主在日支的状态：

| 状态 | S_dedi |
|---|---|
| 帝旺、临官（禄） | +20 |
| 长生、冠带 | +15 |
| 沐浴、衰 | +5 |
| 病、墓 | 0 |
| 死、绝、胎、养 | -10 |

#### 7.1.3 得势 (S_deshi)

四柱中其他干支对日主的关系，逐字加权：

| 关系 | 天干每字 | 地支本气每字 | 地支中气/余气 |
|---|---|---|---|
| 比劫（同类） | +5 | +8 | +3 |
| 印星（生我） | +5 | +8 | +3 |
| 食伤（我生） | -3 | -5 | -2 |
| 财（我克） | -3 | -5 | -2 |
| 官杀（克我） | -5 | -8 | -3 |

#### 7.1.4 强弱标签映射

| S 区间 | 标签 |
|---|---|
| ≥ 70 | 极旺 |
| 50 – 69 | 旺 |
| 30 – 49 | 中和（30-39 偏弱；40-49 偏旺） |
| 10 – 29 | 弱 |
| < 10 | 极弱 |

### 7.2 五行能量量化

基础分：天干 10、地支本气 20、地支中气 8、地支余气 4

**调整**：
- 三合局成立：相应五行 ×3
- 三会方成立：相应五行 ×4
- 六合且化气成立：化出五行 ×2
- 月令本气：相应五行 ×2

### 7.3 刑冲合化判定规则（v1 冻结）

#### 7.3.1 天干五合化气

化气**成功**需同时满足：
1. 相合两干**地位紧贴**（年月、月日、日时）
2. 同柱地支为本气引化（甲己合化土需有辰戌丑未本气）
3. 不被日主反冲

化不成则**只合不化**，相合两干能量各减半。

#### 7.3.2 地支三合局

成立条件：申子辰 / 寅午戌 / 巳酉丑 / 亥卯未 三字齐全且无中间冲克。
半合（缺中神）：能量按 50% 计。
半合（缺角）：能量按 30% 计。

#### 7.3.3 地支六冲

紧贴相冲：被克方能量 ×0.4，克方能量 ×0.8。
隔位相冲：被克方能量 ×0.6，克方能量 ×0.9。
若同时存在三合或三会，**会、合优于冲**，冲解除。

#### 7.3.4 三刑（寅巳申、丑未戌、子卯、自刑）

按用户提要冻结：
- 寅巳申三刑：同柱有木/火/金引化 → 该五行 ×10；无引化 → 火 ×5
- 丑未戌三刑：同柱有土引化 → 土 ×15；无引化 → 土 ×7
- 子卯刑：卯木受伤；若多卯一子，则子水受伤
- 自刑：同柱引化 → ×10；无引化 → ×5

### 7.4 取格局规则

#### 7.4.1 月支本气透干法

1. 检查月支本气是否透出年、月、时干；
2. 若透，以该透干与日主的十神关系定格（不取比劫为正格）；
3. 若本气不透，检查中气/余气是否透出，按力量大小取；
4. 若皆不透，按月支本气与日主的关系直接定格；
5. 若月支为日主的禄、刃，取建禄格或羊刃格。

#### 7.4.2 变格条件

从财、从杀、从儿、从势、从强、从旺、专旺、化气等，每一类有独立的成立条件（见附录 C）。

### 7.5 喜用忌神判定

#### 7.5.1 中和扶抑原则（正格）

- 身强：取克泄之神为用（官杀、食伤、财）
- 身弱：取生扶之神为用（印、比劫）
- 调候优先：寒甚需火、暑甚需水，可覆盖中和扶抑

#### 7.5.2 通关原则

当命局有"两强相争"格局时，取通关五行为用。

#### 7.5.3 v1 简化裁定

- v1 输出 `primary_use_god`（1 个）+ `alternative_use_gods`（0-2 个）+ `taboo_gods`（1-2 个）
- 由 §7.1 强弱判定结果 + §7.4 格局结果机械推出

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

## 9. 版本与治理 (Versioning & Governance)

### 9.1 版本号

采用 **SemVer**：`v[major].[minor].[patch]`

- **patch**：错字修正、CoT 样例增删，不改变评分
- **minor**：增加 Tier、子任务、规则细化（向后兼容）
- **major**：流派变更、评分体系重构（破坏性）

### 9.2 规则冻结期

每个 minor 版本发布后，§7 规则**冻结 6 个月**。期间反馈进入 issue tracker，统一在下一 minor 中处理。

### 9.3 贡献流程

- **数据贡献**：通过 PR 提交 CoT 示例；需附数据来源、annotator、流派标签
- **规则修订**：通过 RFC 流程，至少 2 位独立 reviewer
- **争议裁定**：由维护者（v0.1 阶段 = 项目作者）裁定

### 9.4 维护者承诺

- 每 6 个月发布一个 minor 版本
- 维护至少 24 个月
- 公开 changelog

---

## 10. 引用与许可 (Citation & License)

### 10.1 BibTeX

```bibtex
@misc{bazibench2026,
  title = {Bazi-Bench: A Non-Western Symbolic Reasoning Benchmark for LLMs},
  author = {(Author)},
  year = {2026},
  version = {0.1.0},
  url = {https://...}
}
```

### 10.2 许可证

- 规格文档（本 `.md` 文件）：**CC BY 4.0**
- CoT 数据集：**CC BY-SA 4.0**
- 评分代码（参考实现）：**Apache 2.0**

---

## Appendix A — 流派分歧记录 (Lineage Disagreement Log)

（v0.1 待整理；建议至少记录 10 条核心分歧点及 v1 的裁定）

## Appendix B — 完整规则表 (Complete Rule Tables)

- B.1 完整得令查表（10 天干 × 12 月支）
- B.2 完整 12 长生宫位表
- B.3 完整十神生克表
- B.4 完整藏干表

## Appendix C — 变格成立条件 (Variant Pattern Conditions)

- 从财格 / 从杀格 / 从儿格 / 从势格 / 专旺格 / 化气格 …

## Appendix D — 参考文献 (References)

- 《滴天髓》《滴天髓阐微》
- 《子平真诠》
- 《渊海子平》
- 《三命通会》
- （及其他现代研究著作）

---

**文档结束。**

**下一步建议（给作者本人）：**

1. **优先补完 §7 的完整查表**（附录 B）。这是规则的"基础设施"，没有它后续都不严谨。
2. **写第 2-5 个 CoT 示例**，覆盖：纯阳/纯阴日主、从格、化气格、调候紧急的命局。每个示例至少 8 步推理。
3. **建立 GitHub repo**，把这份草案作为 README 之上的 `SPEC.md`，开 Discussion 收集第一波反馈。
4. **联系 2-3 位八字老师做 reviewer**，对 §7 的量化系数做 sanity check。
5. **同步起草英文版**（spec 双语，CoT 可只中文 + 英文 schema 注释）。
