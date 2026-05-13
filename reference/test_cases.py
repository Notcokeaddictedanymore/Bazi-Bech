"""
test_cases.py — Regression test for all v0.1.1 gold CoT cases.

Verifies that strength.py produces the expected mechanical values for:
  - §8.2 main case (1984-03-15, day master 戊)
  - Case A: 戊土生戌月 极旺
  - Case B: 戊土水重 从财边界
  - Case C: 庚金生子月 调候紧急

Run:
    python test_cases.py
"""

from strength import Pillar, Chart, compute_strength


def _assert_case(name: str, chart: Chart, expected: dict) -> None:
    """Run one case and check all expected mechanical fields."""
    t = compute_strength(chart)
    actual = {
        "S_deling":   t.S_deling,
        "S_dedi":     t.S_dedi,
        "S_deshi":    t.S_deshi,
        "S_modifier": t.S_modifier,
        "S_total":    t.S_total,
        "label":      t.label,
    }
    errors = []
    for k, exp in expected.items():
        got = actual[k]
        if got != exp:
            errors.append(f"    {k}: expected {exp!r}, got {got!r}")
    if errors:
        print(f"✗ {name}")
        for e in errors:
            print(e)
        return False
    print(f"✓ {name}:  S={t.S_total:+4d}  label={t.label}")
    return True


def main():
    print("Running v0.1.1 regression suite\n" + "=" * 50)
    results = []

    # === §8.2 main case ===
    results.append(_assert_case(
        "§8.2 main  (甲子 / 丁卯 / 戊午 / 丁巳, day master 戊)",
        Chart(
            year=Pillar("甲", "子"),
            month=Pillar("丁", "卯"),
            day=Pillar("戊", "午"),
            hour=Pillar("丁", "巳"),
        ),
        expected={
            "S_deling": -15,
            "S_dedi":    20,
            "S_deshi":   12,
            "S_modifier": 0,
            "S_total":   17,
            "label":     "弱",
        },
    ))

    # === Case A: 极旺 ===
    results.append(_assert_case(
        "Case A     (丙午 / 戊戌 / 戊辰 / 丁巳, day master 戊)",
        Chart(
            year=Pillar("丙", "午"),
            month=Pillar("戊", "戌"),
            day=Pillar("戊", "辰"),
            hour=Pillar("丁", "巳"),
        ),
        expected={
            "S_deling":  25,
            "S_dedi":    15,
            "S_deshi":   47,
            "S_modifier": 0,
            "S_total":   87,
            "label":     "极旺",
        },
    ))

    # === Case B: 从财边界 ===
    results.append(_assert_case(
        "Case B     (癸亥 / 壬子 / 戊子 / 甲寅, day master 戊)",
        Chart(
            year=Pillar("癸", "亥"),
            month=Pillar("壬", "子"),
            day=Pillar("戊", "子"),
            hour=Pillar("甲", "寅"),
        ),
        expected={
            "S_deling": -15,
            "S_dedi":   -10,
            "S_deshi":  -31,
            "S_modifier": 0,
            "S_total":  -56,
            "label":     "极弱",
        },
    ))

    # === Case C: 调候紧急 ===
    results.append(_assert_case(
        "Case C     (戊申 / 甲子 / 庚子 / 丁丑, day master 庚)",
        Chart(
            year=Pillar("戊", "申"),
            month=Pillar("甲", "子"),
            day=Pillar("庚", "子"),
            hour=Pillar("丁", "丑"),
        ),
        expected={
            "S_deling": -15,
            "S_dedi":   -10,
            "S_deshi":    5,
            "S_modifier": 0,
            "S_total":  -20,
            "label":     "极弱",
        },
    ))

    # Summary
    print("=" * 50)
    passed = sum(results)
    total = len(results)
    if passed == total:
        print(f"✓ All {total}/{total} cases passed.")
        return 0
    else:
        print(f"✗ {total - passed}/{total} cases failed.")
        return 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
