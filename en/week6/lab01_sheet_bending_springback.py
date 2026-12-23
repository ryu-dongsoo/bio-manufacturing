# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu. All rights reserved.
#   - Affiliation : Dept. of Biosystems Machinery Engineering,
#                   Jeonbuk National University
#   - Author      : Dongsoo Ryu
#   - Contact     : ryudongsoo@jbnu.ac.kr
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 06 Lab 01: Combine Sheet-Metal Cover Bend Allowance (BA), Shearing Force & Springback
[Educational Model-Based Example]
Materials: SPCC (cold-rolled carbon steel), SUS304 (austenitic stainless steel)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
OUT_PNG = HERE / "lab01_sheet_bending_springback.png"


def calc_bend_geometry(l1: float, l2: float, r_in: float, t: float, angle_deg: float) -> dict:
    """Compute bend allowance (BA), outside setback (OSSB), bend deduction (BD), and flat length."""
    alpha = np.deg2rad(angle_deg)
    k = 0.33 if (r_in / t) < 2.0 else 0.50
    ba = alpha * (r_in + k * t)
    ossb = (r_in + t) * np.tan(alpha / 2.0)
    bd = 2.0 * ossb - ba
    l_flat = l1 + l2 - bd
    return {
        "k": k,
        "ba": ba,
        "ossb": ossb,
        "bd": bd,
        "l_flat": l_flat,
    }


def calc_springback(r_in: float, t: float, y_mpa: float, e_mpa: float, alpha_f_deg: float) -> dict:
    """Compute springback factor K_s and overbend angle using Kalpakjian Eq. (16.9)."""
    x = (r_in * y_mpa) / (e_mpa * t)
    ks = 4.0 * (x ** 3) - 3.0 * x + 1.0
    alpha_i_deg = alpha_f_deg / ks
    delta_alpha_deg = alpha_i_deg - alpha_f_deg
    r_final = r_in / ks
    return {
        "ks": ks,
        "alpha_i_deg": alpha_i_deg,
        "delta_alpha_deg": delta_alpha_deg,
        "r_final": r_final,
    }


def main() -> None:
    # Combine side sheet-metal cover dimensions (educational representative values)
    t = 2.0          # Sheet thickness (mm)
    l1 = 120.0       # Outer flange length 1 (mm)
    l2 = 80.0        # Outer flange length 2 (mm)
    width = 250.0    # Cover width (mm)
    r_design = 3.0   # Design inside bend radius (mm), R/t = 1.5
    alpha_target = 90.0  # Target bend angle (deg)
    n_holes = 4      # Mounting bolt holes
    d_hole = 8.0     # Bolt hole diameter (mm)

    materials = {
        "SPCC": {
            "label": "SPCC (Cold-rolled steel)",
            "uts_mpa": 340.0,
            "y_mpa": 205.0,
            "e_mpa": 205000.0,
            "clearance_pct": 0.06,
            "min_rt": 1.0,
            "color": "#0052A5",
        },
        "SUS304": {
            "label": "SUS304 (Stainless steel)",
            "uts_mpa": 580.0,
            "y_mpa": 275.0,
            "e_mpa": 193000.0,
            "clearance_pct": 0.07,
            "min_rt": 1.5,
            "color": "#dc2626",
        },
    }

    geom = calc_bend_geometry(l1, l2, r_design, t, alpha_target)
    l_flat = geom["l_flat"]
    l_blank = 2.0 * (l_flat + width)
    l_pierce = n_holes * np.pi * d_hole
    l_total = l_blank + l_pierce

    print("=== Week 06 Lab 01: Combine Sheet-Metal Cover Bending, Shearing & Springback ===")
    print(f"Thickness t = {t:.1f} mm | Flanges L1 = {l1:.1f} mm, L2 = {l2:.1f} mm | Width w = {width:.1f} mm")
    print(f"Inside radius R = {r_design:.1f} mm (R/t = {r_design/t:.2f}) | Neutral-axis factor k = {geom['k']:.2f}")
    print(f"BA = {geom['ba']:.2f} mm | OSSB = {geom['ossb']:.2f} mm | BD = {geom['bd']:.2f} mm")
    print(f"Flat length L_flat = {l_flat:.2f} mm | Blank perimeter = {l_blank:.2f} mm | 4-hole perimeter = {l_pierce:.2f} mm")
    print()

    shear_results = {}
    for key, mat in materials.items():
        c_mm = mat["clearance_pct"] * t
        f_blank_kn = 0.7 * mat["uts_mpa"] * t * l_blank / 1000.0
        f_pierce_kn = 0.7 * mat["uts_mpa"] * t * l_pierce / 1000.0
        f_total_kn = 0.7 * mat["uts_mpa"] * t * l_total / 1000.0
        sb = calc_springback(r_design, t, mat["y_mpa"], mat["e_mpa"], alpha_target)
        shear_results[key] = {
            "c_mm": c_mm,
            "f_blank_kn": f_blank_kn,
            "f_pierce_kn": f_pierce_kn,
            "f_total_kn": f_total_kn,
            "sb": sb,
        }
        print(f"[{mat['label']}]")
        print(f"  Recommended clearance c ({mat['clearance_pct']*100:.0f}% t) = {c_mm:.2f} mm")
        print(f"  Blanking = {f_blank_kn:.2f} kN | Piercing = {f_pierce_kn:.2f} kN | Combined = {f_total_kn:.2f} kN")
        print(f"  R/t=1.5 springback K_s = {sb['ks']:.4f} | Overbend Δα = {sb['delta_alpha_deg']:.2f} deg")
        print(f"  Die bend angle α_i = {sb['alpha_i_deg']:.2f} deg | Unloaded radius R_f = {sb['r_final']:.3f} mm")

    print("\n--- Springback Overbend Angle by R/t (Target 90 deg) ---")
    for rt_val in [1.0, 1.5, 2.0, 4.0, 6.0, 8.0, 10.0]:
        r_val = rt_val * t
        d_spcc = calc_springback(r_val, t, materials["SPCC"]["y_mpa"], materials["SPCC"]["e_mpa"], alpha_target)["delta_alpha_deg"]
        d_sus = calc_springback(r_val, t, materials["SUS304"]["y_mpa"], materials["SUS304"]["e_mpa"], alpha_target)["delta_alpha_deg"]
        print(f"  R/t = {rt_val:4.1f} (R={r_val:4.1f} mm) | SPCC Δα = {d_spcc:.2f} deg | SUS304 Δα = {d_sus:.2f} deg")

    rt_arr = np.linspace(0.5, 10.0, 200)
    r_arr = rt_arr * t
    da_spcc = np.array([
        calc_springback(rv, t, materials["SPCC"]["y_mpa"], materials["SPCC"]["e_mpa"], alpha_target)["delta_alpha_deg"]
        for rv in r_arr
    ])
    da_sus = np.array([
        calc_springback(rv, t, materials["SUS304"]["y_mpa"], materials["SUS304"]["e_mpa"], alpha_target)["delta_alpha_deg"]
        for rv in r_arr
    ])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 5.0), facecolor="#FFFFFF")
    for ax in (ax1, ax2):
        ax.set_facecolor("#FFFFFF")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="y", color="#e2e8f0", linestyle="--", linewidth=0.8)

    ax1.plot(rt_arr, da_spcc, color="#0052A5", lw=2.5, label="SPCC (Y=205 MPa, E=205 GPa)")
    ax1.plot(rt_arr, da_sus, color="#dc2626", lw=2.5, label="SUS304 (Y=275 MPa, E=193 GPa)")
    ax1.axvline(2.0, color="#64748b", ls=":", lw=1.6, label="k transition (R/t = 2.0)")

    pt_spcc = shear_results["SPCC"]["sb"]["delta_alpha_deg"]
    pt_sus = shear_results["SUS304"]["sb"]["delta_alpha_deg"]
    ax1.scatter([1.5, 1.5], [pt_spcc, pt_sus], color=["#0052A5", "#dc2626"], s=65, zorder=5)
    ax1.annotate(
        f"SPCC: {pt_spcc:.2f}°",
        xy=(1.5, pt_spcc),
        xytext=(2.3, pt_spcc - 0.35),
        fontsize=9,
        color="#0052A5",
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#0052A5", lw=1.0),
    )
    ax1.annotate(
        f"SUS304: {pt_sus:.2f}°",
        xy=(1.5, pt_sus),
        xytext=(1.05, pt_sus + 0.92),
        fontsize=9,
        color="#dc2626",
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.0),
    )

    ax1.set_title("Springback Overbend Angle vs. R/t Ratio (Δα)", fontsize=11.2, fontweight="bold", pad=12, color="#0f172a")
    ax1.set_xlabel("Bend Radius-to-Thickness Ratio (R / t)", fontsize=10, color="#334155")
    ax1.set_ylabel("Overbend Compensation Δα (°)", fontsize=10, color="#334155")
    ax1.set_xlim(0.4, 10.2)
    ax1.set_ylim(0.0, max(da_sus) * 1.18)
    ax1.legend(loc="upper left", frameon=True, facecolor="#FFFFFF", edgecolor="#cbd5e1", fontsize=8.4)

    categories = ["Outer Blanking\n(L=891.5 mm)", "4-Hole Piercing\n(L=100.5 mm)", "Combined Load\n(Simultaneous)"]
    spcc_vals = [
        shear_results["SPCC"]["f_blank_kn"],
        shear_results["SPCC"]["f_pierce_kn"],
        shear_results["SPCC"]["f_total_kn"],
    ]
    sus_vals = [
        shear_results["SUS304"]["f_blank_kn"],
        shear_results["SUS304"]["f_pierce_kn"],
        shear_results["SUS304"]["f_total_kn"],
    ]

    x = np.arange(len(categories))
    w_bar = 0.34
    bars1 = ax2.bar(x - w_bar / 2, spcc_vals, width=w_bar, color="#0052A5", label="SPCC (UTS=340 MPa)")
    bars2 = ax2.bar(x + w_bar / 2, sus_vals, width=w_bar, color="#dc2626", label="SUS304 (UTS=580 MPa)")

    max_val = max(sus_vals)
    for bar in bars1:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + max_val * 0.02, f"{h:.1f}", ha="center", va="bottom", fontsize=8.8, color="#0052A5", fontweight="bold")
    for bar in bars2:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + max_val * 0.02, f"{h:.1f}", ha="center", va="bottom", fontsize=8.8, color="#dc2626", fontweight="bold")

    ax2.set_title("Max Shearing Force (t = 2.0 mm, F = 0.7·UTS·t·L)", fontsize=11.2, fontweight="bold", pad=12, color="#0f172a")
    ax2.set_xticks(x)
    ax2.set_xticklabels(categories, fontsize=9, color="#334155")
    ax2.set_ylabel("Max Shearing Force F (kN)", fontsize=10, color="#334155")
    ax2.set_ylim(0, max_val * 1.22)
    ax2.legend(loc="upper left", frameon=True, facecolor="#FFFFFF", edgecolor="#cbd5e1", fontsize=8.4)

    fig.suptitle(
        "Combine Sheet-Metal Cover (L_flat = 195.75 mm, w = 250 mm): Bending & Shearing Results",
        fontsize=12.6,
        fontweight="bold",
        color="#0f172a",
        y=0.98,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.savefig(OUT_PNG, dpi=160, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\nSaved plot: {OUT_PNG}")


if __name__ == "__main__":
    main()
