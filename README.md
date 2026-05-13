# Bazi-Bench

> **A non-Western symbolic reasoning benchmark for LLMs**, evaluating models' ability to perform multi-step rule-following inference within the formal system of traditional Chinese Ba Zi (八字).

[![Status](https://img.shields.io/badge/status-pre--release-orange)](#status)
[![Version](https://img.shields.io/badge/version-v0.1.1--rc1-blue)](./CHANGELOG.md)
[![License](https://img.shields.io/badge/code-Apache%202.0-green)](./LICENSE)
[![Docs](https://img.shields.io/badge/docs-CC%20BY%204.0-blue)](./LICENSE)
[![Python](https://img.shields.io/badge/python-3.10+-blue)](#quick-start)

---

## 中文摘要

Bazi-Bench 是一个测试大语言模型在**中国传统八字命理**这个形式化符号系统内进行多步推理的基准。它专门评测模型按规则做日历换算、符号映射、强弱判定、取格局、刑冲合化等推理任务的能力。

**关键定位**：本基准明确**不评测命理预测的现实准确性**，对该系统的本体论中立。它只衡量一件事——*模型能否在该形式系统的规则下进行可验证的多步推理*。这一边界设定让 Bazi-Bench 从"算命真伪"争论中剥离，成为一个 non-Western, rule-based, multi-step symbolic reasoning benchmark。

完整规格见 [`SPEC.md`](./SPEC.md)。

---

## What

Existing LLM reasoning benchmarks (GSM8K, MATH, HumanEval, BBH) overwhelmingly draw from Western mathematics, English-language logic, and programming. Bazi-Bench fills four gaps:

- **Non-Western reasoning paradigm** with a complete formal rule system
- **Stable 8+ step inference chains** (vs. GSM8K's typical 2-4 steps)
- **Native Chinese-language domain knowledge** in a low-resource area of training data
- **Verifiable rules, scarce training data** — the system is mechanically computable but rarely covered in pre-training corpora

Each task in Bazi-Bench has a deterministic gold answer derivable from frozen lookup tables and explicit weighting rules. The benchmark evaluates not only final answers but **trace consistency** — whether the model's intermediate steps mechanically lead to its final claim.

---

## Quick Start

```bash
git clone https://github.com/<your-org>/bazi-bench.git
cd bazi-bench

# No dependencies beyond Python 3.10+ stdlib
python reference/test_cases.py
```

Expected output:

```
Running v0.1.1 regression suite
==================================================
✓ §8.2 main  (甲子 / 丁卯 / 戊午 / 丁巳, day master 戊):  S= +17  label=弱
✓ Case A     (丙午 / 戊戌 / 戊辰 / 丁巳, day master 戊):  S= +87  label=极旺
✓ Case B     (癸亥 / 壬子 / 戊子 / 甲寅, day master 戊):  S= -56  label=极弱
✓ Case C     (戊申 / 甲子 / 庚子 / 丁丑, day master 庚):  S= -20  label=极弱
==================================================
✓ All 4/4 cases passed.
```

If all four cases pass, your installation can mechanically reproduce every numeric value in the published gold answers.

---

## What This Benchmark IS / IS NOT

| ✓ Bazi-Bench evaluates | ✗ Bazi-Bench does NOT evaluate |
|---|---|
| Calendar conversion to four pillars | Whether the four pillars predict real-world events |
| Symbol identification (ten gods, hidden stems, etc.) | Whether the symbol assignments are ontologically real |
| Multi-step rule-following inference | Whether the "rules" reflect reality |
| Trace consistency across reasoning steps | Practitioner consensus on individual cases |
| Adherence to declared classical lineage | Truth or falsity of the Ba Zi system as a whole |

This positioning is deliberate. The point is to test **symbolic reasoning capability**, not to enter the debate on traditional Chinese metaphysics. Treating the rule system as a self-contained formal game (the way one would treat Conway's Game of Life or chess endgames) cleanly separates this benchmark from any ontological claims.

---

## A Quick Sample

Given pillars `甲子 / 丁卯 / 戊午 / 丁巳` (day master 戊土), a Tier 4 question asks the model to mechanically compute day-master strength via the four-stage formula:

```
S = S_deling (得令)   ← lookup table B-1 (day master × month branch)
  + S_dedi   (得地)   ← lookup table B-2 (12 long-sheng position on day branch)
  + S_deshi  (得势)   ← table B-3 (ten-god weights) × table B-4 (hidden stems)
  + S_modifier        ← v0.1 returns 0; v0.2 will detect 杀印相生 etc.
```

For this case:

```
S_deling: -15   (戊土生卯月 → 死地)
S_dedi:   +20   (戊土坐午 → 帝旺)
S_deshi:  +12   (10 contributing positions, fully expanded)
S_modifier:  0  (v0.1 baseline)
─────────────────────
S_total:  +17 → label "弱"
```

A model is scored on (a) the final values, (b) the deshi breakdown matching expected ten-god labels, and (c) trace consistency between intermediate steps and the final answer.

The full worked example is in [`SPEC.md`](./SPEC.md) §8, and three additional cases (clearly strong / 从财 boundary / 调候 urgent) are in [`examples/`](./examples/).

---

## Repository Structure

```
bazi-bench/
├── README.md                          ← you are here
├── LICENSE                            ← Apache 2.0 (see Licensing section below)
├── CHANGELOG.md                       ← version history
├── SPEC.md                            ← main specification (v0.1.1)
├── PATCH-v0.1.0-to-v0.1.1.md          ← release notes for the v0.1.1 patch
│
├── appendices/                        ← frozen lookup tables (v0.1)
│   ├── B1-deling.md                   ← 10×12 得令 score table
│   ├── B2-twelve-long-sheng.md        ← 10×12 十二长生 positions
│   ├── B3-ten-gods.md                 ← 10×10 十神 + 得势权重
│   └── B4-hidden-stems.md             ← 12×3 地支藏干
│
├── data/                              ← machine-readable JSON tables
│   ├── deling-v1.json
│   ├── twelve-long-sheng-v1.json
│   ├── ten-gods-v1.json
│   └── hidden-stems-v1.json
│
├── reference/                         ← Python reference implementation
│   ├── strength.py                    ← compute_strength() — §7.1 closed
│   └── test_cases.py                  ← regression suite (4/4 cases)
│
└── examples/                          ← gold CoT cases
    ├── case-A-strong.md               ← S=+87, 极旺
    ├── case-B-cong-cai-boundary.md    ← S=-56, 从财边界
    └── case-C-climate-urgent.md       ← S=-20, 调候紧急
```

---

## Tier System

Bazi-Bench tasks are organized into five tiers, increasing in compositional complexity:

| Tier | Task | Determinism | Status |
|:---:|---|:---:|:---:|
| 1 | 四柱起例 — calendar to four pillars | 100% | ✓ spec'd |
| 2 | 符号识别 — ten gods, hidden stems, neng-sha, void | 100% | ✓ spec'd |
| 3 | 关系判定 — chong, he, hua, hai, xing | ≥95% | ✓ spec'd, partial rules |
| 4 | 综合分析 — day-master strength, pattern, use-god | rule-based | ✓ closed for §7.1; §7.4–7.5 partial |
| 5 | 应用推理 — luck cycles, decade, year interactions | within-system | spec'd |

**v0.1.1-rc1 fully implements Tier 1 + Tier 2 + Tier 4.1 (day-master strength).** Tier 3 and the rest of Tier 4 are spec'd but await formalization in v0.2.

---

## Known v0.1 Limitations

We are explicit about what v0.1 does *not* yet do — each gap is a planned v0.2 deliverable:

1. **No modifier detector** — typical compositional patterns like 杀印相生 (kill-seal mutual generation), 食神制杀 (food-spirit controls kill), 伤官配印 (hurt-officer pairs seal) are recognized in prose but not mechanically added to S
2. **No variant pattern detection** — 从财格 / 从杀格 / 从儿格 / 化气格 etc. are described in §7.4.2 but their automatic detection awaits Appendix C
3. **No climate (调候) modifier** — cold winter charts needing fire, hot summer charts needing water are noted in §7.5.1 but the rule isn't yet a function

Case B in `examples/` is a deliberate stress test: a chart that *would* be 从财格 if not for one hidden stem of root in the hour branch. v0.1's mechanical pipeline correctly returns "极弱" but cannot flag the near-miss without prose annotation.

These limitations are **features for now** — they create headroom for v0.2 and beyond, and they delineate exactly which capability boundary each future release expands.

---

## How To Use This Benchmark

### As an LLM evaluator

For each case in `examples/`:

1. Feed the model the `given_pillars` and the `question`
2. Capture the model's full reasoning trace
3. Score against the gold answer using the rubric in §6 and the table-specific tolerances in each appendix
4. Aggregate per Tier as defined in §6.3

A minimal evaluator script is **not yet provided** (planned for v0.1.2). For now, `reference/strength.py` provides the gold computations directly.

### As a training data source

The fully-expanded CoT traces in `examples/` and `SPEC.md` §8.2 are suitable for fine-tuning models on multi-step Chinese-cultural reasoning. The reference implementation `strength.py` can generate additional gold traces from arbitrary four-pillar inputs.

### As a research artifact

Cite the spec when describing the benchmark; cite individual appendix tables (which are versioned independently) when discussing specific rule designs. See [Citing](#citing) below.

---

## Status

**Current: v0.1.1-rc1** (Release Candidate 1 for v0.1.1)

| Component | State |
|---|---|
| Main spec (SPEC.md) | ✓ frozen for v0.1.1 |
| Appendix tables B-1 through B-4 | ✓ frozen for v0.1 |
| JSON data files | ✓ frozen for v0.1 |
| Reference implementation | ✓ 4/4 regression tests pass |
| Gold CoT cases (§8.2 + A/B/C) | ✓ all mechanically verified |
| Evaluator script | 🔲 planned for v0.1.2 |
| v0.2 modifier system | 🔲 planned 2026-11 |

The pre-release status reflects that v0.1.x has *not yet been used by an external AI lab*. Once we have at least one external use report, v0.1.x will graduate to stable.

---

## v0.2 Roadmap

In rough priority order:

1. **Compositional pattern detector** for 杀印相生, 食神制杀, 伤官配印, 官印相生, 财官双美
2. **Variant pattern (变格) detector** for the 5+ standard 从-格 and 化气格
3. **Climate (调候) modifier** based on month branch + heat/cold balance
4. **Tier 3 full implementation**: chong, he, hua, hai, xing with rule-based outcomes
5. **Lineage parameter** allowing `classical` vs `modern_tongshun` for the contested 12 long-sheng cells (see B-2 §B-2.7)
6. **Day-distribution refinement** of hidden-stem energies based on birth day within the month

Each v0.2 deliverable will include matching gold CoT cases as regression tests, following the engineering discipline established in v0.1.1.

---

## Citing

If you use Bazi-Bench in research or commercial work, please cite:

```bibtex
@misc{bazibench2026,
  title        = {Bazi-Bench: A Non-Western Symbolic Reasoning Benchmark for LLMs},
  author       = {<Author Name>},
  year         = {2026},
  version      = {0.1.1-rc1},
  url          = {https://github.com/<your-org>/bazi-bench},
  note         = {Pre-release}
}
```

When citing a specific appendix (e.g., the 12 long-sheng table), reference its independent version ID:

```bibtex
@misc{bazibench_b2_v01,
  title  = {Bazi-Bench Appendix B-2: Twelve Long-Sheng Palace Positions},
  author = {<Author Name>},
  year   = {2026},
  version = {0.1.0},
  table_id = {bazi-bench/appendix-B/twelve-long-sheng/v0.1}
}
```

---

## Contributing

Contributions are welcomed in five categories:

1. **New gold CoT cases** — see existing examples in `examples/` for the required format. All cases must pass `reference/strength.py` regression checks before submission.
2. **Rule refinement RFCs** — propose changes to a frozen table or scoring rule via issue → RFC document → discussion → PR. v0.1.x rules are frozen; submissions enter the v0.2 candidate pool.
3. **Translation** — currently the spec and appendices are in Chinese with English schema annotations. Full English translations of the appendices would lower the barrier for international AI labs.
4. **Bug reports** — most importantly, *value drifts* between spec prose and JSON tables. Run `reference/test_cases.py`; if it fails, that's a v0.1.x bug.
5. **Cross-school comparison** — well-documented evidence from盲派 / 滴天髓 / 新派 sources that disagrees with a frozen v0.1 value, useful input for v0.2 lineage parameter.

See `CONTRIBUTING.md` (to be written for v0.1.2) for the detailed RFC process.

---

## Licensing

This repository is licensed primarily under **Apache License 2.0** (see [`LICENSE`](./LICENSE)).

| Content type | Files | License |
|---|---|---|
| **Code** | `reference/*.py` | Apache 2.0 |
| **Spec & appendix docs** | `SPEC.md`, `appendices/*.md`, `PATCH-*.md` | Apache 2.0 (also re-licensable under CC BY 4.0 by contributors) |
| **JSON tables** | `data/*.json` | Apache 2.0 |
| **Gold CoT cases** | `examples/*.md` | Apache 2.0 (also re-licensable under CC BY-SA 4.0 by contributors) |

The single-license-with-dual-option scheme keeps adoption simple (Apache 2.0 alone is sufficient for all uses) while allowing contributors who prefer Creative Commons attribution to use either CC license for their contributions. See the spec §10.2 for the original multi-license intent.

> **Practical note**: Apache 2.0 lets you use Bazi-Bench in commercial AI products, including for training and evaluation, with attribution. The "patent grant" clause provides protection against patent trolling.

---

## Acknowledgments

The rule system encoded in this benchmark draws from the classical Ba Zi corpus:

- 《滴天髓》 (*Di Tian Sui* — The Heaven-Pointing Marrow)
- 《滴天髓阐微》 (Ren Tiechiao commentary)
- 《子平真诠》 (*Zi Ping Zhen Quan*)
- 《渊海子平》 (*Yuan Hai Zi Ping*)
- 《三命通会》 (*San Ming Tong Hui*)

The benchmark formalization, scoring rubric, modifier scheme, and engineering tooling are original to this project. Where v0.1 makes a specific judgment among contested classical positions (notably the 阴干 12 long-sheng direction), the choice is documented and the alternatives are preserved for v0.2 cross-school evaluation.

Special thanks to the early reviewers (TBD) who pressure-tested the spec and surfaced the v0.1.0 → v0.1.1 prose-vs-table drift in §8.2 via reference-implementation regression. This kind of "code-first, spec-second" engineering discipline is now embedded in the v0.2 contribution requirements.

---

## Contact

- Issues / RFCs: GitHub Issues on this repository
- Direct inquiry: [email or contact method]
- Discussion / Q&A: GitHub Discussions

---

**Bazi-Bench is a pre-release research artifact. Use with appropriate caveats; treat v0.1.x evaluation results as provisional pending external validation.**
