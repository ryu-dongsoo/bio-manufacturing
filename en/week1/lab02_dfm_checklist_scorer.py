# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu. All rights reserved.
#   - Affiliation : Dept. of Biosystems Machinery Engineering, Jeonbuk National University
#   - Author      : Dongsoo Ryu (ryudongsoo@jbnu.ac.kr)
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 01 Lab 02: DFM 5-Item Quantitative Comparison Across Three Machinery Parts
[Educational Scoring Example]
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PNG = Path(__file__).resolve().parent / "lab02_dfm_checklist_scorer.png"


def main() -> None:
    criteria = ["Q1. Simplicity", "Q2. Tolerances", "Q3. Process Fit", "Q4. Inspectability", "Q5. Safety/Eco"]
    parts = {
        "Sensor Bracket (AM 10)": [4.5, 4.0, 5.0, 3.5, 4.0],
        "Seed Metering Disc (Mold 5k)": [4.0, 4.0, 4.5, 4.5, 4.5],
        "Drive Shaft (CNC 200)": [5.0, 3.5, 4.0, 5.0, 3.5],
    }
    colors = ["#0052A5", "#0d9488", "#64748b"]

    x = np.arange(len(criteria))
    w = 0.25

    fig, ax = plt.subplots(figsize=(9.6, 5.0), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    for idx, (label, vals) in enumerate(parts.items()):
        bars = ax.bar(x + (idx - 1) * w, vals, width=w, color=colors[idx], label=f"{label} (Avg {np.mean(vals):.2f})")
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.08, f"{b.get_height():.1f}", ha="center", fontsize=8.3, color="#334155")

    ax.set_xticks(x)
    ax.set_xticklabels(criteria, fontsize=10, fontweight="bold")
    ax.set_ylim(0, 5.7)
    ax.set_ylabel("DFM Score (1-5)", fontsize=11, fontweight="bold")
    ax.set_title("DFM 5-Item Checklist Comparison Across Three Parts (Example)", fontsize=13.5, fontweight="bold", color="#0f172a", pad=12)
    ax.grid(axis="y", color="#e2e8f0", lw=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=9.2, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3)

    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF", bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
