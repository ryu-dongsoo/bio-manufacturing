# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu. All rights reserved.
#   - Affiliation : Department of Biosystems Machinery Engineering, Jeonbuk National University
#   - Author      : Dongsoo Ryu
#   - Contact     : ryudongsoo@jbnu.ac.kr
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 04 Lab 02: Casting Process Selection Evaluation Table & Bar Chart
- Processes compared: Sand Casting, Permanent Mold, Die Casting (Cold Chamber), Investment Casting
- Parts evaluated: Tractor Engine Block, Irrigation Pump Impeller, Harvester Sensor Bracket
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
OUT_PNG = HERE / "lab02_casting_process_selector.png"

PROCESS_LABELS = ["Sand Casting\n(Green)", "Permanent\nMold", "Die Casting\n(Cold Ch.)", "Investment\n(Lost-Wax)"]
PROCESS_KEYS = ["sand", "permanent", "die", "investment"]
PROCESS_COLORS = ["#0052A5", "#0d9488", "#f59e0b", "#6366f1"]

# Process rating table (0-5 scale, None = alloy/process incompatible)
# Criteria: [Volume Fit, Alloy Compatibility, Thin-Wall, Tolerance & Finish, Cost Efficiency]
WEIGHTS = np.array([0.25, 0.25, 0.15, 0.20, 0.15])
CRITERIA = ["Volume Fit", "Alloy Compat.", "Thin-Wall", "Tol. & Finish", "Cost Eff."]

SCENARIOS = [
    {
        "name": "Tractor Engine Block",
        "spec": "500/yr · Gray Iron (GC250) · Wall 5.0 mm · ±1.5 mm",
        "scores": {
            "sand":       np.array([5.0, 5.0, 3.0, 3.0, 5.0]),
            "permanent":  np.array([2.5, 2.0, 3.0, 3.5, 2.0]),  # ferrous die wear limit
            "die":        None,                                  # high-MP ferrous excluded
            "investment": np.array([3.0, 4.5, 4.5, 4.5, 1.5]),
        },
        "note": {"die": "N/A (high-MP iron)"},
    },
    {
        "name": "Irrigation Pump Impeller",
        "spec": "3,000/yr · Stainless (STS304) · Wall 2.5 mm · ±0.25 mm",
        "scores": {
            "sand":       np.array([3.5, 4.5, 2.0, 2.0, 4.0]),
            "permanent":  None,                                  # unsuitable for STS304
            "die":        None,                                  # high-MP steel excluded
            "investment": np.array([4.6, 5.0, 4.8, 4.8, 3.2]),
        },
        "note": {"permanent": "N/A (high-MP steel)", "die": "N/A (high-MP steel)"},
    },
    {
        "name": "Harvester Sensor Bracket",
        "spec": "50,000/yr · Aluminum (ADC12) · Wall 1.8 mm · ±0.10 mm",
        "scores": {
            "sand":       np.array([1.5, 4.0, 1.5, 1.5, 2.0]),
            "permanent":  np.array([3.5, 4.5, 3.0, 3.5, 3.5]),
            "die":        np.array([5.0, 5.0, 5.0, 4.8, 4.8]),
            "investment": np.array([2.0, 4.5, 4.5, 4.5, 1.8]),
        },
        "note": {},
    },
]


def main() -> None:
    assert abs(WEIGHTS.sum() - 1.0) < 1e-9, "Weights must sum to 1.0"

    print("=" * 88)
    print("[Week 04 Lab 02: Casting Process Selection Table] Weights:",
          ", ".join(f"{c} {w:.2f}" for c, w in zip(CRITERIA, WEIGHTS)))
    print("=" * 88)

    total_table = np.zeros((len(SCENARIOS), len(PROCESS_KEYS)))
    for s_idx, sc in enumerate(SCENARIOS):
        print(f"\n> {sc['name']} ({sc['spec']})")
        best_key, best_score = None, -1.0
        for p_idx, pk in enumerate(PROCESS_KEYS):
            p_name = PROCESS_LABELS[p_idx].replace("\n", " ")
            arr = sc["scores"][pk]
            if arr is None:
                total_table[s_idx, p_idx] = 0.0
                print(f"  - {p_name:22s}: Infeasible ({sc['note'].get(pk, 'alloy constraint')})")
            else:
                tot = float(arr @ WEIGHTS)
                total_table[s_idx, p_idx] = tot
                detail = ", ".join(f"{v:.1f}" for v in arr)
                print(f"  - {p_name:22s}: {tot:.2f} pts  [Scores: {detail}]")
                if tot > best_score:
                    best_score = tot
                    best_key = p_name
        print(f"  => Recommended: {best_key} ({best_score:.2f} / 5.00 pts)")

    # 2-panel visualization (pure white #FFFFFF background)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 6.0), facecolor="#FFFFFF",
                                   gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.subplots_adjust(left=0.065, right=0.97, top=0.84, bottom=0.24, wspace=0.28)

    # Left panel: weighted total scores across 3 parts and 4 processes
    ax1.set_facecolor("#FFFFFF")
    x = np.arange(len(SCENARIOS))
    width = 0.19
    for p_idx, (pk, label, color) in enumerate(zip(PROCESS_KEYS, PROCESS_LABELS, PROCESS_COLORS)):
        vals = total_table[:, p_idx]
        offsets = x + (p_idx - 1.5) * width
        bars = ax1.bar(offsets, vals, width=width, color=color, label=label.replace("\n", " "), edgecolor="#FFFFFF")
        for b, v in zip(bars, vals):
            if v == 0.0:
                ax1.text(b.get_x() + b.get_width() / 2, 0.12, "N/A",
                         ha="center", va="bottom", fontsize=7.3, color="#94a3b8", fontweight="bold", rotation=90)
            else:
                ax1.text(b.get_x() + b.get_width() / 2, v + 0.06, f"{v:.2f}",
                         ha="center", va="bottom", fontsize=7.6, color="#0f172a", fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(["Engine Block\n(500/yr, GC250)", "Pump Impeller\n(3,000/yr, STS304)", "Sensor Bracket\n(50,000/yr, ADC12)"],
                        fontsize=8.9, fontweight="bold", color="#0f172a")
    ax1.set_ylim(0, 5.55)
    ax1.set_ylabel("Weighted Total Score (out of 5.00)", fontsize=10.1, fontweight="bold", color="#0f172a")
    ax1.set_title("Weighted Process Scores by Part Scenario", fontsize=11.4, fontweight="bold", pad=12, color="#0f172a")
    ax1.grid(True, axis="y", linestyle=":", color="#cbd5e1", alpha=0.85)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2, fontsize=8.0,
               frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    # Right panel: stacked criterion contributions for each winning process
    ax2.set_facecolor("#FFFFFF")
    winner_keys = ["sand", "investment", "die"]
    winner_titles = ["Engine Block\n(Sand)", "Pump Impeller\n(Investment)", "Sensor Bracket\n(Die Casting)"]
    crit_colors = ["#0052A5", "#0d9488", "#14b8a6", "#f59e0b", "#64748b"]
    y_pos = np.arange(len(winner_keys))
    left_acc = np.zeros(len(winner_keys))

    for c_idx, (c_name, w_val, cc) in enumerate(zip(CRITERIA, WEIGHTS, crit_colors)):
        contrib = np.array([SCENARIOS[i]["scores"][winner_keys[i]][c_idx] * w_val for i in range(3)])
        ax2.barh(y_pos, contrib, left=left_acc, height=0.52, color=cc, edgecolor="#FFFFFF",
                 label=f"{c_name} ({w_val*100:.0f}%)")
        for i, val in enumerate(contrib):
            if val >= 0.42:
                ax2.text(left_acc[i] + val / 2, y_pos[i], f"{val:.2f}",
                         ha="center", va="center", fontsize=7.6, color="#FFFFFF", fontweight="bold")
        left_acc += contrib

    for i, tot in enumerate(left_acc):
        ax2.text(tot + 0.08, y_pos[i], f"{tot:.2f}",
                 ha="left", va="center", fontsize=8.7, fontweight="bold", color="#0f172a")

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(winner_titles, fontsize=9.1, fontweight="bold", color="#0f172a")
    ax2.invert_yaxis()
    ax2.set_xlim(0, 5.65)
    ax2.set_xlabel("Weighted Contribution (Sum / 5.00)", fontsize=10.0, fontweight="bold", color="#0f172a")
    ax2.set_title("Criterion Breakdown of Winning Processes", fontsize=11.4, fontweight="bold", pad=12, color="#0f172a")
    ax2.grid(True, axis="x", linestyle=":", color="#cbd5e1", alpha=0.85)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2, fontsize=7.8,
               frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    fig.suptitle(
        "Week 04 Lab 02: Casting Process Selection by Volume, Alloy, Wall Thickness & Tolerance",
        fontsize=12.4, fontweight="bold", color="#0f172a", y=0.95
    )
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\n[Saved] {OUT_PNG}")


if __name__ == "__main__":
    main()
