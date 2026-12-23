# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu (유동수). All rights reserved.
#   - Affiliation : Department of Biosystems Machinery Engineering, Jeonbuk National University
#   - Author      : Dongsoo Ryu
#   - Contact     : ryudongsoo@jbnu.ac.kr
#   - Course      : Bioindustrial Mechanical Technology (생물산업기계공작법)
# =============================================================================

"""
Week 03 Lab 01: ISO Hole-Basis Fits (H7/g6, k6, p6) & Axial Tolerance Stack-Up (Worst-Case vs RSS)
Target: Tractor transmission drive shaft–bearing–spacer assembly (Nominal Ø50 mm, ISO 286-2)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PNG = Path(__file__).resolve().parent / "lab01_tolerance_stackup.png"


def main() -> None:
    # 1. ISO 286-2 hole-basis fits for Ø50 mm (over 30 up to 50 mm), unit: µm
    nominal_d = 50.000
    hole_h7 = (0.0, 25.0)  # (EI, ES)
    shafts = {
        "g6 (Clearance)": (-25.0, -9.0),     # (ei, es)
        "k6 (Transition)": (2.0, 18.0),
        "p6 (Interference)": (26.0, 42.0),
    }

    print("=== [1] Ø50 mm Hole-Basis (H7) Fit Clearance / Interference ===")
    print(f"Hole H7: {nominal_d + hole_h7[0]/1000:.3f} ~ {nominal_d + hole_h7[1]/1000:.3f} mm (EI=0, ES=+25 µm)")
    for label, (ei, es) in shafts.items():
        c_min = hole_h7[0] - es
        c_max = hole_h7[1] - ei
        c_mid = 0.5 * (c_min + c_max)
        print(
            f"  H7/{label}: shaft {nominal_d + ei/1000:.3f}~{nominal_d + es/1000:.3f} mm "
            f"| min={c_min:+.1f} µm, max={c_max:+.1f} µm, mean={c_mid:+.1f} µm"
        )

    # 2. Axial tolerance stack-up of drive shaft–bearing–spacer assembly (unit: mm)
    # Gap G = L_housing - (L_brgA + L_spacer + L_gear + L_brgB)
    parts = [
        ("Housing cavity (+)", 120.000, 0.040, +1),
        ("Bearing A width (-)", 25.000, 0.020, -1),
        ("Spacer width (-)", 45.000, 0.030, -1),
        ("Gear hub width (-)", 30.000, 0.025, -1),
        ("Bearing B width (-)", 19.850, 0.020, -1),
    ]

    g_nom = sum(sign * nom for _, nom, _, sign in parts)
    t_wc = sum(tol for _, _, tol, _ in parts)
    t_rss = float(np.sqrt(sum(tol ** 2 for _, _, tol, _ in parts)))
    reduction_pct = (1.0 - t_rss / t_wc) * 100.0
    sigma_rss = t_rss / 3.0

    print("\n=== [2] Axial End-Play Stack-Up (Worst-Case vs RSS) ===")
    for name, nom, tol, _ in parts:
        print(f"  {name:20s}: {nom:7.3f} ± {tol:.3f} mm")
    print(f"  Nominal gap G_nom      = {g_nom:+.4f} mm ({g_nom*1000:+.1f} µm)")
    print(
        f"  Worst-Case (WC)        : ±{t_wc:.4f} mm (±{t_wc*1000:.1f} µm) "
        f"-> [{g_nom - t_wc:+.4f}, {g_nom + t_wc:+.4f}] mm"
    )
    print(
        f"  Statistical (RSS, ±3σ) : ±{t_rss:.4f} mm (±{t_rss*1000:.1f} µm) "
        f"-> [{g_nom - t_rss:+.4f}, {g_nom + t_rss:+.4f}] mm"
    )
    print(f"  RSS band reduction     : {reduction_pct:.1f}%")

    # 3. Two-panel figure (pure white #FFFFFF background)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.6), facecolor="#FFFFFF")
    fig.subplots_adjust(wspace=0.28, top=0.81, bottom=0.15, left=0.14, right=0.97)

    # Left panel: Ø50 H7 vs g6/k6/p6 tolerance zones
    ax1.set_facecolor("#FFFFFF")
    y_pos = [3, 2, 1, 0]
    zone_names = ["H7 (Hole)", "g6 (Clearance)", "k6 (Transition)", "p6 (Interference)"]
    zone_ranges = [hole_h7, shafts["g6 (Clearance)"], shafts["k6 (Transition)"], shafts["p6 (Interference)"]]
    zone_colors = ["#0052A5", "#0d9488", "#d97706", "#dc2626"]

    ax1.axvline(0, color="#0f172a", lw=1.2, ls="--", label="Basic size line (0 µm)")
    for y, (lo, hi), col in zip(y_pos, zone_ranges, zone_colors):
        ax1.barh(y, hi - lo, left=lo, height=0.48, color=col, alpha=0.88, edgecolor="#0f172a", lw=0.8)
        if lo < 0:
            txt_x, ha = lo - 1.5, "right"
        elif hi >= 30:
            txt_x, ha = lo - 1.5, "right"
        else:
            txt_x, ha = hi + 1.5, "left"
        ax1.text(txt_x, y, f"{lo:+.0f}~{hi:+.0f} µm", va="center", ha=ha, fontsize=8.8, fontweight="bold", color="#0f172a")

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(zone_names, fontsize=9.2, fontweight="bold")
    ax1.set_xlim(-46, 52)
    ax1.set_xlabel("Deviation from basic size (µm)", fontsize=10.5, fontweight="bold")
    ax1.set_title("Ø50 mm Hole-Basis Fit Zones (ISO 286-2)", fontsize=11.5, fontweight="bold", color="#0f172a", pad=10)
    ax1.grid(axis="x", color="#e2e8f0", lw=0.7)
    ax1.legend(loc="lower left", fontsize=8.8, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Right panel: Axial stack-up Worst-Case vs RSS normal distribution
    ax2.set_facecolor("#FFFFFF")
    x = np.linspace(-0.02, 0.32, 400)
    pdf = (1.0 / (sigma_rss * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x - g_nom) / sigma_rss) ** 2)

    ax2.plot(x, pdf, color="#0052A5", lw=2.5, label=f"RSS Normal (σ={sigma_rss*1000:.1f} µm)")
    mask_rss = (x >= g_nom - t_rss) & (x <= g_nom + t_rss)
    ax2.fill_between(x[mask_rss], pdf[mask_rss], color="#bae6fd", alpha=0.65, label=f"RSS ±3σ (±{t_rss*1000:.1f} µm)")

    ax2.axvline(g_nom, color="#0f172a", lw=1.2, ls=":")
    ax2.axvline(g_nom - t_wc, color="#dc2626", lw=1.8, ls="--", label=f"Worst-Case (±{t_wc*1000:.1f} µm)")
    ax2.axvline(g_nom + t_wc, color="#dc2626", lw=1.8, ls="--")

    y_top = pdf.max()
    ax2.text(g_nom, y_top * 1.04, f"Nominal {g_nom:.3f} mm", ha="center", fontsize=8.8, fontweight="bold", color="#0f172a")
    ax2.text(g_nom - t_wc + 0.004, y_top * 0.56, f"WC min\n{g_nom-t_wc:.3f}", ha="left", fontsize=8.5, color="#b91c1c", fontweight="bold")
    ax2.text(g_nom + t_wc - 0.004, y_top * 0.56, f"WC max\n{g_nom+t_wc:.3f}", ha="right", fontsize=8.5, color="#b91c1c", fontweight="bold")

    ax2.set_ylim(0, y_top * 1.40)
    ax2.set_xlim(-0.02, 0.32)
    ax2.set_xlabel("Axial assembly clearance G (mm)", fontsize=10.5, fontweight="bold")
    ax2.set_ylabel("Probability density", fontsize=10.5, fontweight="bold")
    ax2.set_title("Drive-Shaft Stack-Up: Worst-Case vs RSS", fontsize=11.5, fontweight="bold", color="#0f172a", pad=12)
    ax2.grid(True, color="#e2e8f0", lw=0.7)
    ax2.legend(loc="upper center", ncol=2, fontsize=8.0, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Tractor Transmission Shaft–Bearing Fit & Axial Tolerance Stack-Up", fontsize=13.5, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\nSaved: {OUT_PNG}")


if __name__ == "__main__":
    main()
