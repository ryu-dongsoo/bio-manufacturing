# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu. All rights reserved.
#   - Affiliation : Dept. of Biosystems Machinery Engineering, Jeonbuk National University
#   - Author      : Dongsoo Ryu (ryudongsoo@jbnu.ac.kr)
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 02 Lab 01: Weighted Material Selection Matrix & 5-Axis Radar Chart
- Applies Ashby-style constraint screening before weighted scoring.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE.parents[1] / "assets" / "ks_materials_db.csv"
OUT_PNG = HERE / "lab01_material_selection_matrix.png"


def main() -> None:
    df = pd.read_csv(CSV_PATH)
    cases = {
        "Tiller Blade": {
            "cols": ["strength_toughness_1to5", "wear_1to5", "lightweight_1to5", "formability_1to5", "cost_score_1to5"],
            "labels": ["Strength/\nToughness", "Wear", "Lightweight", "Machinability", "Cost Score"],
            "weights": np.array([0.30, 0.35, 0.05, 0.15, 0.15]),
            "mask": df["yield_mpa"] >= 250,
        },
        "Seed Metering Disc": {
            "cols": ["strength_toughness_1to5", "corrosion_food_1to5", "lightweight_1to5", "formability_1to5", "cost_score_1to5"],
            "labels": ["Strength", "Corrosion/\nHygiene", "Lightweight", "Formability", "Cost Score"],
            "weights": np.array([0.15, 0.20, 0.25, 0.25, 0.15]),
            "mask": df["corrosion_food_1to5"] >= 4,
        },
        "Food Hopper": {
            "cols": ["strength_toughness_1to5", "corrosion_food_1to5", "lightweight_1to5", "formability_1to5", "cost_score_1to5"],
            "labels": ["Strength", "Corrosion/\nHygiene", "Lightweight", "Weldability", "Cost Score"],
            "weights": np.array([0.25, 0.45, 0.00, 0.20, 0.10]),
            "mask": (df["corrosion_food_1to5"] >= 5) | (df["material_id"] == "AL6061_T6"),
        },
    }

    winners = {}
    for part, cfg in cases.items():
        w = cfg["weights"]
        assert abs(w.sum() - 1.0) < 1e-6, f"Weight sum error for {part}: {w.sum()}"
        sub = df[cfg["mask"]].reset_index(drop=True)
        scores = sub[cfg["cols"]].to_numpy(dtype=float)
        totals = scores @ w
        order = np.argsort(totals)[::-1]
        print(f"\n[{part}] (screened candidates: {len(sub)})")
        for rank, idx in enumerate(order[:3], 1):
            print(f"  #{rank}: {sub.loc[idx, 'name_en']} ({totals[idx]:.2f})")
        winners[part] = (sub.loc[order[0], "name_en"], totals[order[0]])

    fig = plt.figure(figsize=(11.6, 5.4), facecolor="#FFFFFF")
    blade = cases["Tiller Blade"]
    b_sub = df[blade["mask"]].reset_index(drop=True)
    b_scores = b_sub[blade["cols"]].to_numpy(dtype=float)
    b_totals = b_scores @ blade["weights"]
    top3 = np.argsort(b_totals)[::-1][:3]

    angles = np.linspace(0, 2 * np.pi, len(blade["labels"]), endpoint=False).tolist()
    angles += angles[:1]
    ax1 = fig.add_subplot(121, polar=True, facecolor="#FFFFFF")
    colors = ["#0052A5", "#0d9488", "#f59e0b"]
    for c, idx in zip(colors, top3):
        vals = b_scores[idx].tolist() + [b_scores[idx][0]]
        ax1.plot(angles, vals, color=c, lw=2.3, label=f"{b_sub.loc[idx, 'name_en']} ({b_totals[idx]:.2f})")
        ax1.fill(angles, vals, color=c, alpha=0.14)
    ax1.set_xticks(angles[:-1])
    ax1.set_xticklabels(blade["labels"], fontsize=9.2, fontweight="bold", color="#0f172a")
    ax1.tick_params(axis="x", pad=13)
    ax1.set_ylim(0, 5.2)
    ax1.set_yticks([1, 2, 3, 4, 5])
    ax1.set_title("Tiller Blade: Top 3 Candidate Radar", fontsize=11.5, fontweight="bold", pad=22)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), fontsize=8.8, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    ax2 = fig.add_subplot(122, facecolor="#FFFFFF")
    part_names = list(cases.keys())
    x = np.arange(len(part_names))
    top_scores = [winners[p][1] for p in part_names]
    bars = ax2.bar(x, top_scores, width=0.52, color=["#0052A5", "#0d9488", "#334155"])
    for b, p in zip(bars, part_names):
        short = winners[p][0].split(" (")[0]
        ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.08, f"{winners[p][1]:.2f}\n({short})", ha="center", fontsize=8.8, fontweight="bold", color="#0f172a")
    ax2.set_xticks(x)
    ax2.set_xticklabels(part_names, fontsize=9.6, fontweight="bold")
    ax2.set_ylim(0, 5.2)
    ax2.set_ylabel("Weighted Total Score (1-5)", fontsize=10.5, fontweight="bold")
    ax2.set_title("Winning Candidate Score (Post-Screening)", fontsize=11.5, fontweight="bold", pad=14)
    ax2.grid(axis="y", color="#e2e8f0", lw=0.7)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Biosystems Machinery Material Selection Matrix (Educational DB)", fontsize=13.5, fontweight="bold", color="#0f172a", y=0.98)
    fig.tight_layout(rect=[0, 0.08, 1, 0.93])
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
