# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu (유동수). All rights reserved.
#   - Affiliation : Dept. of Biosystems Machinery Engineering,
#                   Jeonbuk National University
#   - Author      : Dongsoo Ryu
#   - Contact     : ryudongsoo@jbnu.ac.kr
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 07 Lab 02: 6-Item DfAM Design Audit and AM (FDM/SLS) vs CNC Break-Even Analysis
Target Part: Agricultural Spray Nozzle Manifold / Lightweight Sensor Bracket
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
OUT_PNG = HERE / "lab02_dfam_design_audit.png"


def evaluate_dfam() -> pd.DataFrame:
    items = [
        {"item": "Min Wall Thickness",      "before": 0.8,  "after": 2.0,  "rule": ">= 1.2 mm", "unit": "mm", "weight": 0.20, "pass_b": False, "pass_a": True, "score_b": 40, "score_a": 95},
        {"item": "Overhang Angle (vs Z)",   "before": 62.0, "after": 38.0, "rule": "<= 45 deg", "unit": "deg","weight": 0.20, "pass_b": False, "pass_a": True, "score_b": 35, "score_a": 92},
        {"item": "Horiz. Hole Diameter",    "before": 2.5,  "after": 5.0,  "rule": ">= 4.0 mm", "unit": "mm", "weight": 0.15, "pass_b": False, "pass_a": True, "score_b": 45, "score_a": 90},
        {"item": "Boss/Pin Aspect (H/D)",   "before": 6.0,  "after": 3.0,  "rule": "<= 4.0",    "unit": "-",  "weight": 0.15, "pass_b": False, "pass_a": True, "score_b": 50, "score_a": 88},
        {"item": "Consolidated Parts",      "before": 6.0,  "after": 1.0,  "rule": "<= 2 ea",   "unit": "ea", "weight": 0.15, "pass_b": False, "pass_a": True, "score_b": 30, "score_a": 100},
        {"item": "Mass Reduction Rate",     "before": 0.0,  "after": 38.5, "rule": ">= 25.0%",  "unit": "%",  "weight": 0.15, "pass_b": False, "pass_a": True, "score_b": 20, "score_a": 96},
    ]
    return pd.DataFrame(items)


def breakeven_params() -> dict:
    # Educational model unit cost parameters (Fixed KRW, Variable KRW/part)
    return {
        "FDM (PETG)":   {"fixed": 40_000.0,  "var": 14_200.0, "color": "#0D9488", "ls": "--"},
        "SLS (PA12)":   {"fixed": 240_000.0, "var": 9_200.0,  "color": "#0052A5", "ls": "-"},
        "CNC (Al6061)": {"fixed": 650_000.0, "var": 5_100.0,  "color": "#DC2626", "ls": "-."},
    }


def make_plot(df_audit: pd.DataFrame, proc: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.6), facecolor="#FFFFFF")
    fig.patch.set_facecolor("#FFFFFF")

    # Panel A: 6-Item DfAM Score Comparison
    y = np.arange(len(df_audit))
    h = 0.34
    labels = df_audit["item"].tolist()[::-1]
    sb = df_audit["score_b"].values[::-1]
    sa = df_audit["score_a"].values[::-1]

    b1 = ax1.barh(y - h / 2, sb, height=h, color="#94A3B8", label="Initial Design")
    b2 = ax1.barh(y + h / 2, sa, height=h, color="#0052A5", label="DfAM Redesigned")
    ax1.axvline(70, color="#DC2626", ls="--", lw=1.3, label="Pass Threshold (70)")

    for bar, val in zip(b1, sb):
        ax1.text(val + 1.8, bar.get_y() + bar.get_height() / 2, f"{val}", va="center", ha="left", fontsize=8.0, color="#334155", fontweight="bold")
    for bar, val in zip(b2, sa):
        ax1.text(val + 1.8, bar.get_y() + bar.get_height() / 2, f"{val}", va="center", ha="left", fontsize=8.0, color="#0052A5", fontweight="bold")

    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=9.6, fontweight="bold")
    ax1.set_xlim(0, 118)
    ax1.set_xlabel("DfAM Readiness Score (pts)", fontsize=10.5, fontweight="bold")
    ax1.set_title("(a) 6-Item DfAM Design Audit Score Comparison", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax1.grid(axis="x", color="#E2E8F0", lw=0.7)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.5, ncol=3)

    # Panel B: AM (FDM/SLS) vs CNC Break-Even Comparison
    q = np.linspace(10, 260, 400)
    for name, p in proc.items():
        c_unit = (p["fixed"] / q + p["var"]) / 1000.0
        ax2.plot(q, c_unit, color=p["color"], ls=p["ls"], lw=2.3, label=name)

    q_fdm_sls = (proc["SLS (PA12)"]["fixed"] - proc["FDM (PETG)"]["fixed"]) / (proc["FDM (PETG)"]["var"] - proc["SLS (PA12)"]["var"])
    c_fdm_sls = (proc["FDM (PETG)"]["fixed"] / q_fdm_sls + proc["FDM (PETG)"]["var"]) / 1000.0

    q_sls_cnc = (proc["CNC (Al6061)"]["fixed"] - proc["SLS (PA12)"]["fixed"]) / (proc["SLS (PA12)"]["var"] - proc["CNC (Al6061)"]["var"])
    c_sls_cnc = (proc["SLS (PA12)"]["fixed"] / q_sls_cnc + proc["SLS (PA12)"]["var"]) / 1000.0

    q_fdm_cnc = (proc["CNC (Al6061)"]["fixed"] - proc["FDM (PETG)"]["fixed"]) / (proc["FDM (PETG)"]["var"] - proc["CNC (Al6061)"]["var"])
    c_fdm_cnc = (proc["FDM (PETG)"]["fixed"] / q_fdm_cnc + proc["FDM (PETG)"]["var"]) / 1000.0

    ax2.scatter([q_fdm_sls, q_fdm_cnc, q_sls_cnc], [c_fdm_sls, c_fdm_cnc, c_sls_cnc], color="#0F172A", s=55, zorder=5)

    ax2.annotate(
        f"FDM<->SLS: {q_fdm_sls:.0f} ea\n({c_fdm_sls*1000:,.0f} KRW)",
        xy=(q_fdm_sls, c_fdm_sls),
        xytext=(q_fdm_sls + 14, c_fdm_sls + 6.5),
        fontsize=8.2, fontweight="bold", color="#0F172A",
        arrowprops=dict(arrowstyle="->", color="#0D9488", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.25", fc="#FFFFFF", ec="#CBD5E1"),
    )
    ax2.annotate(
        f"SLS<->CNC: {q_sls_cnc:.0f} ea\n({c_sls_cnc*1000:,.0f} KRW)",
        xy=(q_sls_cnc, c_sls_cnc),
        xytext=(q_sls_cnc + 24, c_sls_cnc + 6.0),
        fontsize=8.2, fontweight="bold", color="#0F172A",
        arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.25", fc="#FFFFFF", ec="#CBD5E1"),
    )
    ax2.annotate(
        f"FDM<->CNC: {q_fdm_cnc:.1f} ea",
        xy=(q_fdm_cnc, c_fdm_cnc),
        xytext=(q_fdm_cnc - 46, c_fdm_cnc - 5.2),
        fontsize=7.9, fontweight="bold", color="#334155",
        arrowprops=dict(arrowstyle="->", color="#64748B", lw=1.1),
        bbox=dict(boxstyle="round,pad=0.2", fc="#FFFFFF", ec="#CBD5E1"),
    )

    ax2.set_xlim(10, 260)
    ax2.set_ylim(5, 36)
    ax2.set_xlabel("Production Volume Q (parts)", fontsize=10.5, fontweight="bold")
    ax2.set_ylabel("Unit Cost C(Q) (kKRW / part)", fontsize=10.5, fontweight="bold")
    ax2.set_title("(b) AM (FDM/SLS) vs CNC Break-Even Comparison", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax2.grid(True, color="#E2E8F0", lw=0.7)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper right", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.8)

    fig.suptitle("6-Item DfAM Design Audit & AM vs CNC Break-Even Analysis [Educational Model]", fontsize=13.0, fontweight="bold", color="#0F172A", y=0.98)
    fig.tight_layout(rect=[0, 0.05, 1, 0.93])
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)


def main() -> None:
    df_audit = evaluate_dfam()
    proc = breakeven_params()

    w_before = float((df_audit["score_b"] * df_audit["weight"]).sum())
    w_after = float((df_audit["score_a"] * df_audit["weight"]).sum())
    pass_b = int(df_audit["pass_b"].sum())
    pass_a = int(df_audit["pass_a"].sum())

    print("=== 6-Item DfAM Design Audit Table ===")
    print(df_audit[["item", "before", "after", "unit", "rule", "score_b", "score_a", "pass_a"]].to_string(index=False))
    print(f"\nInitial pass: {pass_b}/6 ({pass_b/6*100:.1f}%) | Weighted score: {w_before:.1f}")
    print(f"Redesigned pass: {pass_a}/6 ({pass_a/6*100:.1f}%) | Weighted score: {w_after:.1f} (+{w_after - w_before:.1f})")

    q_fdm_sls = (proc["SLS (PA12)"]["fixed"] - proc["FDM (PETG)"]["fixed"]) / (proc["FDM (PETG)"]["var"] - proc["SLS (PA12)"]["var"])
    c_fdm_sls = proc["FDM (PETG)"]["fixed"] / q_fdm_sls + proc["FDM (PETG)"]["var"]

    q_sls_cnc = (proc["CNC (Al6061)"]["fixed"] - proc["SLS (PA12)"]["fixed"]) / (proc["SLS (PA12)"]["var"] - proc["CNC (Al6061)"]["var"])
    c_sls_cnc = proc["SLS (PA12)"]["fixed"] / q_sls_cnc + proc["SLS (PA12)"]["var"]

    q_fdm_cnc = (proc["CNC (Al6061)"]["fixed"] - proc["FDM (PETG)"]["fixed"]) / (proc["FDM (PETG)"]["var"] - proc["CNC (Al6061)"]["var"])
    c_fdm_cnc = proc["FDM (PETG)"]["fixed"] / q_fdm_cnc + proc["FDM (PETG)"]["var"]

    print("\n=== AM (FDM/SLS) vs CNC Break-Even Points ===")
    print(f"Q_BE (FDM <-> SLS) : {q_fdm_sls:.1f} ea | Unit cost: {c_fdm_sls:,.0f} KRW")
    print(f"Q_BE (FDM <-> CNC) : {q_fdm_cnc:.1f} ea | Unit cost: {c_fdm_cnc:,.0f} KRW")
    print(f"Q_BE (SLS <-> CNC) : {q_sls_cnc:.1f} ea | Unit cost: {c_sls_cnc:,.0f} KRW")

    print("\n=== Best Process by Production Volume ===")
    for qty in [10, 40, 75, 100, 200]:
        costs = {n: p["fixed"] / qty + p["var"] for n, p in proc.items()}
        best = min(costs, key=costs.get)
        print(f"Q = {qty:3d} ea -> Best: {best:12s} ({costs[best]:,.0f} KRW/part)")

    make_plot(df_audit, proc)
    print(f"\nSaved: {OUT_PNG}")


if __name__ == "__main__":
    main()
