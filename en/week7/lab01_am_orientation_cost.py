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
Week 07 Lab 01: 3D Printing Cost and Build Time by Orientation, Layer Height, and Material
Target Part: Lightweight Agricultural Ultrasonic Sensor Bracket
[Educational Model-Based Example]
"""

import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
OUT_PNG = HERE / "lab01_am_orientation_cost.png"

# Part geometry assumptions (lightweight sensor bracket, 90 x 55 x 40 mm envelope)
V_PART_CM3 = 42.0       # Gross part volume (cm³)
V_SHELL_CM3 = 18.0      # Solid wall / top-bottom volume (cm³)
INFILL_RATIO = 0.35     # Internal gyroid infill fraction (35%)
V_EFF_CM3 = V_SHELL_CM3 + INFILL_RATIO * (V_PART_CM3 - V_SHELL_CM3)

# Build orientation parameters (flat 0° / tilted 45° / upright 90°)
ORIENTATIONS = {
    0:  {"label": "0° (Flat)",    "z_height_mm": 40.0, "support_ratio": 0.08},
    45: {"label": "45° (Tilted)", "z_height_mm": 67.2, "support_ratio": 0.22},
    90: {"label": "90° (Upright)","z_height_mm": 90.0, "support_ratio": 0.35},
}

# Flow factor by layer height (normalized to 0.20 mm)
LAYER_HEIGHTS = {
    0.12: 0.65,
    0.20: 1.00,
    0.28: 1.28,
}

# Material properties and unit cost assumptions
MATERIALS = {
    "PLA":   {"density": 1.24, "price_krw_g": 28.0,  "flow_cm3_h": 10.5, "mach_krw_h": 3500.0, "z_strength_ratio": 0.58},
    "PETG":  {"density": 1.27, "price_krw_g": 34.0,  "flow_cm3_h": 8.8,  "mach_krw_h": 3800.0, "z_strength_ratio": 0.68},
    "PA-CF": {"density": 1.15, "price_krw_g": 115.0, "flow_cm3_h": 6.5,  "mach_krw_h": 5500.0, "z_strength_ratio": 0.78},
}

SETUP_TIME_H = 0.25         # Preheat and bed leveling setup (15 min)
LAYER_OVERHEAD_S = 2.0      # Per-layer travel/cooling overhead (s)
POST_BASE_KRW = 1200.0      # Base inspection and post-processing fee (KRW)
POST_SUP_KRW_CM3 = 250.0    # Support removal cost per cm³ (KRW/cm³)


def compute_table() -> pd.DataFrame:
    rows = []
    for mat_name, mp in MATERIALS.items():
        for orient_deg, op in ORIENTATIONS.items():
            v_sup = V_PART_CM3 * op["support_ratio"]
            v_total = V_EFF_CM3 + v_sup
            for lh_mm, flow_factor in LAYER_HEIGHTS.items():
                n_layers = math.ceil(op["z_height_mm"] / lh_mm)
                q_eff = mp["flow_cm3_h"] * flow_factor
                t_print_h = (v_total / q_eff) + (n_layers * LAYER_OVERHEAD_S / 3600.0)
                t_total_h = SETUP_TIME_H + t_print_h

                mass_g = v_total * mp["density"]
                c_mat = mass_g * mp["price_krw_g"]
                c_mach = t_total_h * mp["mach_krw_h"]
                c_post = POST_BASE_KRW + v_sup * POST_SUP_KRW_CM3
                c_total = c_mat + c_mach + c_post

                rows.append({
                    "material": mat_name,
                    "orientation_deg": orient_deg,
                    "layer_height_mm": lh_mm,
                    "layers": n_layers,
                    "support_cm3": round(v_sup, 2),
                    "mass_g": round(mass_g, 1),
                    "print_time_h": round(t_print_h, 2),
                    "total_time_h": round(t_total_h, 2),
                    "mat_cost_krw": round(c_mat),
                    "mach_cost_krw": round(c_mach),
                    "post_cost_krw": round(c_post),
                    "total_cost_krw": round(c_total),
                    "z_strength_ratio": mp["z_strength_ratio"],
                })
    return pd.DataFrame(rows)


def make_plot(df: pd.DataFrame) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.6), facecolor="#FFFFFF")
    fig.patch.set_facecolor("#FFFFFF")

    # Panel A: Total cost breakdown at 0.20 mm layer height
    sub_a = df[df["layer_height_mm"] == 0.20].copy()
    mats = list(MATERIALS.keys())
    orients = [0, 45, 90]
    x = np.arange(len(mats))
    w = 0.25

    c_mat_color = "#0052A5"
    c_mach_color = "#0D9488"
    c_post_color = "#F59E0B"

    for i, deg in enumerate(orients):
        xpos = x + (i - 1) * (w + 0.02)
        d = sub_a[sub_a["orientation_deg"] == deg].set_index("material").loc[mats]
        m_vals = d["mat_cost_krw"].values / 1000.0
        mc_vals = d["mach_cost_krw"].values / 1000.0
        p_vals = d["post_cost_krw"].values / 1000.0
        totals = d["total_cost_krw"].values / 1000.0

        ax1.bar(xpos, m_vals, width=w, color=c_mat_color, label="Material" if i == 0 else "")
        ax1.bar(xpos, mc_vals, width=w, bottom=m_vals, color=c_mach_color, label="Machine" if i == 0 else "")
        ax1.bar(xpos, p_vals, width=w, bottom=m_vals + mc_vals, color=c_post_color, label="Post-Proc" if i == 0 else "")

        for xp, tot in zip(xpos, totals):
            ax1.text(xp, tot + 0.9, f"{tot:.1f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#0F172A")
            ax1.text(xp, 0.7, f"{deg}°", ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#FFFFFF")

    ax1.set_xticks(x)
    ax1.set_xticklabels(mats, fontsize=10.5, fontweight="bold")
    ax1.set_ylabel("Total Unit Cost (kKRW / part)", fontsize=10.5, fontweight="bold")
    ax1.set_ylim(0, 56)
    ax1.set_title("(a) Total Cost by Material & Orientation (0.20 mm Layer)", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax1.grid(axis="y", color="#E2E8F0", lw=0.7)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.8, ncol=3)

    # Panel B: PETG total build time by orientation and layer height
    sub_b = df[df["material"] == "PETG"].copy()
    lhs = [0.12, 0.20, 0.28]
    colors_b = ["#003366", "#0052A5", "#38BDF8"]
    xb = np.arange(len(orients))

    for j, lh in enumerate(lhs):
        xpos = xb + (j - 1) * (w + 0.02)
        d = sub_b[sub_b["layer_height_mm"] == lh].set_index("orientation_deg").loc[orients]
        vals = d["total_time_h"].values
        bars = ax2.bar(xpos, vals, width=w, color=colors_b[j], label=f"Layer {lh:.2f} mm")
        for bar, v in zip(bars, vals):
            ax2.text(bar.get_x() + bar.get_width() / 2.0, v + 0.16, f"{v:.2f}h", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#0F172A")

    ax2.set_xticks(xb)
    ax2.set_xticklabels([ORIENTATIONS[o]["label"] for o in orients], fontsize=10.2, fontweight="bold")
    ax2.set_ylabel("Total Build Time (incl. 0.25 h setup, h)", fontsize=10.5, fontweight="bold")
    ax2.set_ylim(0, 10.6)
    ax2.set_title("(b) PETG Total Build Time by Orientation & Layer Height", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax2.grid(axis="y", color="#E2E8F0", lw=0.7)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper left", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.8)

    fig.suptitle("FDM Process Parameter Cost & Build Time Comparison (Sensor Bracket) [Educational Model]", fontsize=13.0, fontweight="bold", color="#0F172A", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)


def main() -> None:
    df = compute_table()
    print(f"[Part Basis] Effective material volume V_eff = {V_EFF_CM3:.2f} cm³ (shell {V_SHELL_CM3:.1f} cm³, infill {INFILL_RATIO*100:.0f}%)")
    print("\n=== Summary Table at 0.20 mm Layer Height (9 cases) ===")
    s20 = df[df["layer_height_mm"] == 0.20][
        ["material", "orientation_deg", "support_cm3", "mass_g", "total_time_h", "mat_cost_krw", "mach_cost_krw", "post_cost_krw", "total_cost_krw"]
    ]
    print(s20.to_string(index=False))

    print("\n=== PETG Full Orientation x Layer Height Summary (9 cases) ===")
    sp = df[df["material"] == "PETG"][
        ["orientation_deg", "layer_height_mm", "layers", "support_cm3", "total_time_h", "total_cost_krw"]
    ]
    print(sp.to_string(index=False))

    print("\n=== Lowest / Highest Cost Cases (all 27 cases) ===")
    c_min = df.loc[df["total_cost_krw"].idxmin()]
    c_max = df.loc[df["total_cost_krw"].idxmax()]
    print(f"Lowest cost : {c_min['material']} / {c_min['orientation_deg']}° / {c_min['layer_height_mm']:.2f} mm -> {c_min['total_cost_krw']:,} KRW ({c_min['total_time_h']:.2f} h)")
    print(f"Highest cost: {c_max['material']} / {c_max['orientation_deg']}° / {c_max['layer_height_mm']:.2f} mm -> {c_max['total_cost_krw']:,} KRW ({c_max['total_time_h']:.2f} h)")

    make_plot(df)
    print(f"\nSaved: {OUT_PNG}")


if __name__ == "__main__":
    main()
