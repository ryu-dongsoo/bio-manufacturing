# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu. All rights reserved.
#   - Affiliation : Dept. of Biosystems Machinery Engineering, Jeonbuk National University
#   - Author      : Dongsoo Ryu (ryudongsoo@jbnu.ac.kr)
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 01 Lab 01: Manufacturing Process Break-Even Analysis (AM vs CNC vs Injection Molding)
[Educational Model-Based Example]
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
CSV_PATH = HERE.parents[1] / "assets" / "process_cost_params.csv"
OUT_PNG = HERE / "lab01_breakeven_analysis.png"


def main() -> None:
    df = pd.read_csv(CSV_PATH).set_index("process_id")
    f_am, v_am = float(df.loc["AM", "fixed_cost_krw"]), float(df.loc["AM", "variable_cost_krw"])
    f_cnc, v_cnc = float(df.loc["CNC", "fixed_cost_krw"]), float(df.loc["CNC", "variable_cost_krw"])
    f_mold, v_mold = float(df.loc["MOLD", "fixed_cost_krw"]), float(df.loc["MOLD", "variable_cost_krw"])

    q_be1 = (f_cnc - f_am) / (v_am - v_cnc)
    q_be2 = (f_mold - f_cnc) / (v_cnc - v_mold)
    c_be1 = f_am / q_be1 + v_am
    c_be2 = f_cnc / q_be2 + v_cnc

    print(f"Q_BE1 (AM <-> CNC)   : {q_be1:,.1f} units | Unit cost: {c_be1:,.0f} KRW")
    print(f"Q_BE2 (CNC <-> MOLD) : {q_be2:,.1f} units | Unit cost: {c_be2:,.0f} KRW")

    q = np.logspace(1, 5, 400)
    fig, ax = plt.subplots(figsize=(9.5, 5.4), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.plot(q, (f_am / q + v_am) / 1000, color="#64748b", lw=2.3, ls="--", label="Additive Mfg (AM)")
    ax.plot(q, (f_cnc / q + v_cnc) / 1000, color="#0052A5", lw=2.6, label="CNC Machining")
    ax.plot(q, (f_mold / q + v_mold) / 1000, color="#0d9488", lw=2.5, label="Injection Molding")

    ax.scatter([q_be1, q_be2], [c_be1 / 1000, c_be2 / 1000], color="#dc2626", s=65, zorder=5)
    ax.annotate(
        f"Q_BE1 ≈ {q_be1:.0f} units\n(AM -> CNC)",
        xy=(q_be1, c_be1 / 1000),
        xytext=(q_be1 * 1.45, c_be1 / 1000 + 6.5),
        fontsize=9.5,
        fontweight="bold",
        color="#1e293b",
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.3),
    )
    ax.annotate(
        f"Q_BE2 ≈ {q_be2:,.0f} units\n(CNC -> Molding)",
        xy=(q_be2, c_be2 / 1000),
        xytext=(q_be2 * 0.14, c_be2 / 1000 - 4.0),
        fontsize=9.5,
        fontweight="bold",
        color="#1e293b",
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.3),
    )

    ax.set_xscale("log")
    ax.set_xlim(10, 100_000)
    ax.set_ylim(0, 26)
    ax.set_xlabel("Annual Production Quantity Q (units, Log Scale)", fontsize=11, fontweight="bold")
    ax.set_ylabel("Unit Cost C(Q) (k KRW / unit)", fontsize=11, fontweight="bold")
    ax.set_title("Manufacturing Process Break-Even Curves (Sensor Bracket Example)", fontsize=13.5, fontweight="bold", color="#0f172a", pad=12)
    ax.grid(True, which="both", color="#e2e8f0", lw=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=10)

    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
