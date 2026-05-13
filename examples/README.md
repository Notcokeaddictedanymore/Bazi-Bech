# Bazi-Bench Additional Gold CoT Cases — v0.1

**Status:** Released alongside spec v0.1.1
**Date:** 2026-05-13
**Cases:** A (clearly strong), B (从财 boundary), C (调候紧急)

All numeric values in this document were **first produced by `strength.py`** and only then written into the gold answers. Each case includes a `reference_run` block showing the exact mechanical output that the gold answer must match.

---

## Overview & Purpose

§8.2 of the main spec demonstrates a "balanced" case (S=+17, 弱). These three additional cases stress-test the system at its extremes and at its known limitations:

| Case | 卖点 | 主要测试目标 |
|---|---|---|
| **A** | 戊土生戌月，极旺 (S=+87) | 极旺端机械准确性；多印多比叠加；中余气的累积贡献 |
| **B** | 戊土水重无根 (S=-56) | 从财格边界；v0.1 无变格检测的限制；机械正确但语义偏差 |
| **C** | 庚金生子月，火寒 (S=-20) | 调候紧急；v0.1 无 modifier 的限制；用神依靠 prose 论断 |

这三个案例 + §8.2 主案例共四个 gold examples，覆盖：
- **强弱光谱的四个区域**：极旺 (A: +87) → 中和 (§8.2: +17) → 极弱 (C: -20) → 极弱深 (B: -56)
- **三种 v0.1 局限**：modifier 缺失 (§8.2)、变格未检测 (B)、调候未形式化 (C)

---

## Cross-Cutting Analysis: 这三个案例集体测试的 v0.1 限制

| 限制 | §8.2 案例 | Case A | Case B | Case C |
|---|:---:|:---:|:---:|:---:|
| **modifier 缺位**（杀印相生、食神制杀等组合） | 暴露 ✓ | — | — | 暴露 ✓ |
| **变格未检测**（从财、从杀、从儿、从势、专旺、化气） | — | — | 暴露 ✓ | — |
| **调候未形式化**（寒暖燥湿调候规则） | — | — | — | 暴露 ✓ |
| **极旺命的反向用神逻辑**（取食伤泄秀 vs 取印扶身） | — | 暴露 ✓ | — | — |

四案例合计暴露 **v0.2 必须实现的四类升级**：

1. **Compositional pattern detector**（modifier 实现）—— §8.2 + Case C 需要
2. **Variant pattern detector**（变格判定）—— Case B 需要  
3. **Climate modifier**（调候规则）—— Case C 需要
4. **Strength-based use-god switching**（强弱反向取用）—— Case A 需要

这套案例集**还不完整**——还缺：
- 化气格 (e.g. 甲己合化土)
- 专旺格 (e.g. 木气专一)
- 官印相生格 (与杀印相生平行)
- 财官双美格

**建议 v0.2 → v0.3 路线时为每类新规则配套 1-2 个 gold CoT 案例，作为该规则的回归测试样本。**

## Reference Implementation Cross-Check

应用所有三个案例至 `strength.py` 应得到如下输出（已通过实测验证）：

```
=== Case A: 丙午 / 戊戌 / 戊辰 / 丁巳 ===
S_deling=+25, S_dedi=+15, S_deshi=+47, S_total=+87, label=极旺

=== Case B: 癸亥 / 壬子 / 戊子 / 甲寅 ===
S_deling=-15, S_dedi=-10, S_deshi=-31, S_total=-56, label=极弱

=== Case C: 戊申 / 甲子 / 庚子 / 丁丑 ===
S_deling=-15, S_dedi=-10, S_deshi=+5,  S_total=-20, label=极弱
```

任何 v0.1.x 实现必须与上述六个数字精确匹配。若不匹配则属于实现 bug，应排查表查询、加权应用、藏干展开三个环节。


---

## Case files in this directory

- [`case-A-strong.md`](./case-A-strong.md) — 戊土生戌月，S=+87，极旺
- [`case-B-cong-cai-boundary.md`](./case-B-cong-cai-boundary.md) — 戊土水重，S=-56，从财边界
- [`case-C-climate-urgent.md`](./case-C-climate-urgent.md) — 庚金子月，S=-20，调候紧急

The §8.2 main case lives in [`../SPEC.md`](../SPEC.md) §8.

---

**This README is the overview document for `examples/`. Each case file is self-contained and can be loaded independently for benchmark evaluation.**
