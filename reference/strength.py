"""
bazibench/strength.py

Reference implementation of §7.1 day-master strength calculation
for Bazi-Bench v0.1.

Tables consumed (must be JSON files alongside this script):
  - deling-v1.json             (B-1: 得令)
  - twelve-long-sheng-v1.json  (B-2: 得地)
  - ten-gods-v1.json           (B-3: 十神 + 得势权重)
  - hidden-stems-v1.json       (B-4: 藏干)

Run:
    python strength.py
"""

from __future__ import annotations
import json
from dataclasses import dataclass, field
from pathlib import Path

# ---------- Data loading ----------

_DATA_DIR = Path(__file__).parent.parent / "data"


def _load(name: str) -> dict:
    path = _DATA_DIR / f"{name}.json"
    if not path.exists():
        raise FileNotFoundError(
            f"Cannot find {path}. Expected location: <repo>/data/{name}.json"
        )
    return json.loads(path.read_text(encoding="utf-8"))


B1 = _load("deling-v1")
B2 = _load("twelve-long-sheng-v1")
B3 = _load("ten-gods-v1")
B4 = _load("hidden-stems-v1")


# ---------- Data structures ----------

@dataclass
class Pillar:
    stem: str
    branch: str

    def __str__(self) -> str:
        return f"{self.stem}{self.branch}"


@dataclass
class Chart:
    year: Pillar
    month: Pillar
    day: Pillar
    hour: Pillar

    @property
    def day_master(self) -> str:
        return self.day.stem

    def __str__(self) -> str:
        return f"{self.year} / {self.month} / {self.day} / {self.hour}"


@dataclass
class DeshiItem:
    position: str   # "年干", "日支本气", ...
    char: str       # 天干字
    ten_god: str    # "七杀", "正印", ...
    weight: int


@dataclass
class StrengthTrace:
    S_deling: int
    S_dedi: int
    S_deshi: int
    S_modifier: int
    S_total: int
    label: str
    deshi_breakdown: list = field(default_factory=list)


# ---------- Core lookups ----------

def lookup_deling(day_master: str, month_branch: str) -> int:
    return B1["matrix"][day_master][month_branch]


def lookup_dedi(day_master: str, day_branch: str) -> int:
    return B2["score_matrix"][day_master][day_branch]


def lookup_ten_god(day_master: str, other_stem: str) -> str:
    return B3["ten_gods_matrix"][day_master][other_stem]


# ---------- Strength components ----------

def compute_deshi(chart: Chart) -> tuple[int, list[DeshiItem]]:
    dm = chart.day_master
    stem_w = B3["deshi_weights"]["stem_position"]
    main_w = B3["deshi_weights"]["branch_main_qi_position"]
    mid_w  = B3["deshi_weights"]["branch_middle_or_residual_qi_position"]
    breakdown: list[DeshiItem] = []

    # Other three stems (day stem itself excluded)
    for label, p in [("年干", chart.year), ("月干", chart.month), ("时干", chart.hour)]:
        tg = lookup_ten_god(dm, p.stem)
        breakdown.append(DeshiItem(label, p.stem, tg, stem_w[tg]))

    # All four branches incl. day branch (per §B-4.5)
    branch_positions = [
        ("年支", chart.year), ("月支", chart.month),
        ("日支", chart.day),  ("时支", chart.hour),
    ]
    for label, p in branch_positions:
        hidden = B4["hidden_stems_matrix"][p.branch]
        for qi_key, qi_label, weight_table in [
            ("main_qi",     "本气", main_w),
            ("middle_qi",   "中气", mid_w),
            ("residual_qi", "余气", mid_w),
        ]:
            stem = hidden[qi_key]
            if stem is None:
                continue
            tg = lookup_ten_god(dm, stem)
            breakdown.append(DeshiItem(f"{label}{qi_label}", stem, tg, weight_table[tg]))

    total = sum(item.weight for item in breakdown)
    return total, breakdown


def compute_modifier(chart: Chart) -> int:
    """v0.1: always 0. v0.2 will detect 杀印相生, 食神制杀, 调候紧急, etc."""
    return 0


def map_label(score: int) -> str:
    """Per spec §7.1.4."""
    if score >= 70:  return "极旺"
    if score >= 50:  return "旺"
    if score >= 40:  return "中和偏旺"
    if score >= 30:  return "中和偏弱"
    if score >= 10:  return "弱"
    return "极弱"


def compute_strength(chart: Chart) -> StrengthTrace:
    dm = chart.day_master
    S_deling = lookup_deling(dm, chart.month.branch)
    S_dedi   = lookup_dedi(dm, chart.day.branch)
    S_deshi, breakdown = compute_deshi(chart)
    S_mod    = compute_modifier(chart)
    S_total  = S_deling + S_dedi + S_deshi + S_mod
    return StrengthTrace(
        S_deling=S_deling, S_dedi=S_dedi, S_deshi=S_deshi,
        S_modifier=S_mod, S_total=S_total, label=map_label(S_total),
        deshi_breakdown=breakdown,
    )


# ---------- Reporting ----------

def format_trace(chart: Chart, t: StrengthTrace) -> str:
    lines = [
        f"四柱:    {chart}",
        f"日主:    {chart.day_master}",
        "",
        f"S_deling (得令): {t.S_deling:+d}",
        f"S_dedi   (得地): {t.S_dedi:+d}",
        f"S_deshi  (得势): {t.S_deshi:+d}",
        "  逐字明细:",
    ]
    for it in t.deshi_breakdown:
        lines.append(f"    {it.position:<5s} {it.char} → {it.ten_god:<3s} {it.weight:+d}")
    lines += [
        f"S_modifier:     {t.S_modifier:+d}  (v0.1 baseline; v0.2 待形式化)",
        "-" * 44,
        f"S_total:        {t.S_total:+d}",
        f"标签:           {t.label}",
    ]
    return "\n".join(lines)


# ---------- Regression test: spec §8.2 case ----------

def test_spec_section_8_2():
    """1984-03-15 10:00 男 (mechanical v0.1 baseline)."""
    chart = Chart(
        year=Pillar("甲", "子"),
        month=Pillar("丁", "卯"),
        day=Pillar("戊", "午"),
        hour=Pillar("丁", "巳"),
    )
    t = compute_strength(chart)
    print(format_trace(chart, t))

    assert t.S_deling   == -15, f"S_deling expected -15, got {t.S_deling}"
    assert t.S_dedi     ==  20, f"S_dedi expected +20, got {t.S_dedi}"
    assert t.S_deshi    ==  12, f"S_deshi expected +12, got {t.S_deshi}"
    assert t.S_modifier ==   0, f"S_modifier expected 0, got {t.S_modifier}"
    assert t.S_total    ==  17, f"S_total expected 17, got {t.S_total}"
    assert t.label      == "弱", f"label expected '弱', got '{t.label}'"

    print("\n✓ Mechanical baseline matches B-1 ~ B-4 tables.")
    print("\nDiscrepancies surfaced vs spec §8.2 prose (recommend v0.1.1 patch):")
    print("  - step 7  prose: S_deling = -10   ⇒ table B-1 says -15")
    print("  - step 10 prose: S_modifier = +10 ⇒ v0.1 baseline has no modifier")
    print("  - final  prose: S_total  = 32     ⇒ mechanical baseline = 17")


if __name__ == "__main__":
    test_spec_section_8_2()
