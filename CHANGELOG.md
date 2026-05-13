# Changelog

All notable changes to Bazi-Bench are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.1.1-rc1] — 2026-05-13

Release candidate 1 for v0.1.1. Triggered by reference-implementation regression
testing surfacing prose-vs-table inconsistencies in v0.1.0-draft §8.2.

### Fixed

- **SPEC §8.2 step 7**: S_deling for 戊×卯 corrected from `-10` to `-15`
  per Appendix B-1 frozen table.
- **SPEC §8.2 step 9**: S_deshi calculation now includes branch middle qi and
  residual qi per `appendices/B4-hidden-stems.md` §B-4.5; recomputed from `+8` to `+12`.
- **SPEC §8.2 step 10**: Manual `+10` modifier for 杀印相生 explicitly marked as
  a v0.2 placeholder; v0.1 mechanical baseline does not apply any modifier.
- **SPEC §8.2 step 11**: S_total recomputed from `28` to `17`.
- **SPEC §8.2 final_answer**: `strength_score` updated `28 → 17`;
  `strength_label` updated `弱偏中和 → 弱`; summary rewritten.
- **SPEC §8.3 gold_answer**: `strength_score` row updated; label tolerance simplified.

### Added

- **SPEC §8.4 (new)**: "Reference implementation cross-check" — documenting
  that all §8.2 values are mechanically reproducible by `reference/strength.py`.
- **Reference implementation**: `reference/strength.py` — ~150-line Python
  implementation of §7.1 day-master strength calculation. Loads four JSON
  tables (B-1 through B-4) and provides `compute_strength(chart)` plus a
  human-readable trace formatter.
- **Regression test suite**: `reference/test_cases.py` — exercises four gold
  cases (§8.2 main + Cases A/B/C). All 4/4 pass at v0.1.1-rc1.
- **Three additional gold CoT cases** (`examples/`):
  - `case-A-strong-earth.md`: 戊土生戌月，S=+87，极旺 — tests strong end of spectrum
    and reverse use-god logic (取食伤泄秀 vs 取印扶身)
  - `case-B-cong-cai-boundary.md`: 戊土水重无根，S=-56，极弱 — tests 从财 variant
    pattern boundary (有戊余气根 → 不真从)
  - `case-C-climate-urgent.md`: 庚金生子月，S=-20，极弱 — tests 调候紧急 reasoning
    (用神=丁火 调候+正官)
- **`examples/README.md`**: cross-cutting analysis of which v0.1 limitations
  each case exposes (modifier, variant detection, climate, reverse use-god).
- **Document metadata**: spec version `0.1.0-draft` → `0.1.1`; status
  `Draft / Pre-release` → `Released`.

### Unchanged

- All scoring rules in §6.
- All formal rules in §7.
- All four frozen lookup tables (`appendices/B1.md` ~ `appendices/B4.md`)
  and their JSON data files (`data/*.json`).
- Input/output schema in §3–§5.
- Versioning policy in §9 and licensing in §10.

### Migration Notes

Any v0.1.0 implementation that hard-coded `28 / 弱偏中和` from §8.2 prose
should upgrade to v0.1.1. Correct implementations derive values from the
B-1 + B-2 + B-3 + B-4 table chain; `reference/test_cases.py` verifies this.

### Engineering Discipline Update

Following the patch process, the contribution policy now requires:

> Any PR introducing new numbers or new rules MUST include a reference
> implementation update plus passing regression tests.

This requirement is documented in spec §9.3.

---

## [0.1.0-draft] — 2026-05-13 (pre-release, superseded)

Initial draft. Superseded same-day by v0.1.1-rc1.

### Added

- **Main specification** (now `SPEC.md`): 10 sections covering positioning,
  lineage declaration, input/output schema, task tiers, CoT format, scoring,
  formal rules, worked example, versioning, and licensing.
- **Four frozen lookup tables** (`appendices/B1.md` ~ `B4.md`):
  - **B-1** 得令 score table (10 day-masters × 12 month-branches)
  - **B-2** 十二长生 palace positions and S_dedi scores (10 × 12)
  - **B-3** 十神 reference (10 × 10) with S_deshi weights
  - **B-4** 地支藏干 (12 branches × main/middle/residual qi)
- **JSON data files** (`data/*.json`): machine-readable versions of all four
  appendix tables, frozen at v0.1.
- **§8.2 worked example**: 1984-03-15 case, 14-step CoT trace (later patched
  to v0.1.1 — see Fixed section above).

### Notes

- This version is retained in the changelog for traceability only; the
  associated spec file no longer exists in the repository (replaced by
  v0.1.1's `SPEC.md`).
- See `PATCH-v0.1.0-to-v0.1.1.md` at repo root for the full diff.

---

## Upcoming — v0.2 (planned 2026-11)

Planned scope (subject to change):

- **Compositional pattern detector** (杀印相生, 食神制杀, 伤官配印, 官印相生)
  with formalized modifier additions to S.
- **Variant pattern (变格) detector**: 从财、从杀、从儿、从势、专旺、化气 with
  Appendix C completing the detection rules.
- **Climate (调候) modifier**: 寒暖燥湿规则 formalized as a function of
  month-branch + chart heat/cold balance.
- **Tier 3 full implementation**: chong, he, hua, hai, xing with rule-based
  outcomes (currently spec'd but partial).
- **Lineage parameter**: `classical` (default, current v0.1) vs `modern_tongshun`
  for the contested 阴干 12 long-sheng cells (see B-2 §B-2.7).
- **Day-distribution refinement** of hidden-stem energies based on the birth
  day within the month.
- **Evaluator script**: end-to-end benchmark runner with per-Tier scoring.

Each v0.2 deliverable will include matching gold CoT cases as regression
tests, per the engineering discipline established in v0.1.1.

---

*Note on dates: v0.1.0-draft and v0.1.1-rc1 share the same calendar day
because the patch was applied the day the regression test surfaced the
issue. This is a deliberate "fast-fix" pattern; future minor versions
will typically have longer gaps reflecting actual development cycles.*
