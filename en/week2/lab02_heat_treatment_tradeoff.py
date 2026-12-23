# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu. All rights reserved.
#   - Affiliation : Dept. of Biosystems Machinery Engineering, Jeonbuk National University
#   - Author      : Dongsoo Ryu (ryudongsoo@jbnu.ac.kr)
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 02 Lab 02: Tempering Temperature vs. Hardness (HRC) and Toughness Trade-off
[Conceptual Educational Curve]
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PNG = Path(__file__).resolve().parent / "lab02_heat_treatment_tradeoff.png"


def main() -> None:
    for hb in (150, 200, 250, 300):
        print(f"HB={hb} -> est. UTS ≈ {3.45 * hb:.0f} MPa")

    temp_c = np.linspace(150, 650, 120)
    hrc = 61.0 - 0.068 * (temp_c - 150) + 0.000018 * (temp_c - 150) ** 2
    toughness_j = 14.0 + 76.0 / (1.0 + np.exp(-(temp_c - 430.0) / 70.0))

    fig, ax1 = plt.subplots(figsize=(9.5, 5.2), facecolor="#FFFFFF")
    ax1.set_facecolor("#FFFFFF")
    ln1 = ax1.plot(temp_c, hrc, color="#0052A5", lw=2.8, label="Hardness (HRC)")
    ax1.set_xlabel("Tempering Temperature (°C)", fontsize=11, fontweight="bold")
    ax1.set_ylabel("Hardness (HRC)", fontsize=11, fontweight="bold", color="#0052A5")
    ax1.tick_params(axis="y", labelcolor="#0052A5")
    ax1.set_ylim(20, 68)
    ax1.grid(True, color="#e2e8f0", lw=0.7)

    ax2 = ax1.twinx()
    ln2 = ax2.plot(temp_c, toughness_j, color="#dc2626", lw=2.6, ls="--", label="Impact Toughness (J, illustrative)")
    ax2.set_ylabel("Impact Toughness (J, illustrative)", fontsize=11, fontweight="bold", color="#dc2626")
    ax2.tick_params(axis="y", labelcolor="#dc2626")
    ax2.set_ylim(0, 105)

    ax1.axvspan(450, 560, color="#dbeafe", alpha=0.45)
    ax1.text(505, 63.5, "Q&T Balance\nWindow", ha="center", fontsize=9.2, fontweight="bold", color="#1e3a8a")

    lines = ln1 + ln2
    ax1.legend(lines, [l.get_label() for l in lines], loc="center left", frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=10)
    ax1.set_title("Hardness vs. Toughness Trade-off with Tempering Temperature", fontsize=13.2, fontweight="bold", color="#0f172a", pad=12)
    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)

    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
