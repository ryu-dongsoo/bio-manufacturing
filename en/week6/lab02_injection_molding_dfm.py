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
Week 06 Lab 02: Precision Seeder Metering Plate & Sprayer Nozzle Housing
Injection Clamping Force, Cooling Time & DFM 6-Item Defect Audit
[Educational Model-Based Example]
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
OUT_PNG = HERE / "lab02_injection_molding_dfm.png"


def calc_clamping_force(a_single_mm2: float, n_cav: int, a_runner_mm2: float, p_cav_mpa: float, sf: float = 1.15) -> dict:
    """Compute injection clamping force from projected area and cavity pressure."""
    a_proj_mm2 = n_cav * a_single_mm2 + a_runner_mm2
    f_raw_kn = p_cav_mpa * a_proj_mm2 / 1000.0
    f_design_kn = f_raw_kn * sf
    f_design_tf = f_design_kn / 9.80665
    return {
        "a_proj_cm2": a_proj_mm2 / 100.0,
        "f_raw_kn": f_raw_kn,
        "f_design_kn": f_design_kn,
        "f_design_tf": f_design_tf,
    }


def calc_cooling_time(t_mm: float, alpha_mm2_s: float, t_melt: float, t_mold: float, t_eject: float) -> float:
    """Estimate minimum cooling time (s) using 1D transient plate conduction."""
    ratio = (4.0 / np.pi) * ((t_melt - t_mold) / (t_eject - t_mold))
    return (t_mm ** 2) / ((np.pi ** 2) * alpha_mm2_s) * np.log(ratio)


def main() -> None:
    parts = [
        {
            "name": "Seeder Metering\nPlate (POM)",
            "short": "Seeder Metering Plate",
            "resin": "POM (Crystalline, shrinkage 2.0%)",
            "t_mm": 3.0,
            "a_single_mm2": float(np.pi * (90.0 ** 2)),  # Ø180 mm disk
            "n_cav": 2,
            "a_runner_mm2": 2500.0,
            "p_cav_mpa": 45.0,
            "alpha": 0.085,
            "t_melt": 205.0,
            "t_mold": 80.0,
            "t_eject": 115.0,
            "press_tf": 300,
            "color": "#0052A5",
        },
        {
            "name": "Sprayer Nozzle\nHousing (PA66-GF30)",
            "short": "Sprayer Nozzle Housing",
            "resin": "PA66-GF30 (Crystalline, shrinkage 0.7%)",
            "t_mm": 2.8,
            "a_single_mm2": 4800.0,  # 80 x 60 mm
            "n_cav": 4,
            "a_runner_mm2": 3200.0,
            "p_cav_mpa": 55.0,
            "alpha": 0.110,
            "t_melt": 285.0,
            "t_mold": 90.0,
            "t_eject": 160.0,
            "press_tf": 180,
            "color": "#0d9488",
        },
        {
            "name": "Sensor Waterproof\nCase (PC/ABS)",
            "short": "Sensor Waterproof Case",
            "resin": "PC/ABS (Amorphous, shrinkage 0.5%)",
            "t_mm": 2.2,
            "a_single_mm2": 11200.0,  # 140 x 80 mm
            "n_cav": 2,
            "a_runner_mm2": 2200.0,
            "p_cav_mpa": 40.0,
            "alpha": 0.095,
            "t_melt": 260.0,
            "t_mold": 70.0,
            "t_eject": 105.0,
            "press_tf": 130,
            "color": "#64748b",
        },
    ]

    print("=== Week 06 Lab 02: Injection Clamping Force & Cooling Time (SF = 1.15) ===")
    clamp_tfs = []
    cool_secs = []
    for p in parts:
        cf = calc_clamping_force(p["a_single_mm2"], p["n_cav"], p["a_runner_mm2"], p["p_cav_mpa"], sf=1.15)
        tc = calc_cooling_time(p["t_mm"], p["alpha"], p["t_melt"], p["t_mold"], p["t_eject"])
        clamp_tfs.append(cf["f_design_tf"])
        cool_secs.append(tc)
        print(f"\n[{p['short']} | {p['resin']}]")
        print(f"  Cavities = {p['n_cav']} | Projected area A_proj = {cf['a_proj_cm2']:.1f} cm² | Pressure P_cav = {p['p_cav_mpa']:.0f} MPa")
        print(f"  Raw force = {cf['f_raw_kn']:.1f} kN | Design force (x1.15) = {cf['f_design_kn']:.1f} kN ({cf['f_design_tf']:.1f} tf)")
        print(f"  Recommended press = {p['press_tf']} tf | Thickness t = {p['t_mm']:.1f} mm | Cooling time = {tc:.1f} s")

    tc_thick = calc_cooling_time(4.5, 0.085, 205.0, 80.0, 115.0)
    print(f"\n[Thickness sensitivity] Metering plate t: 3.0 mm ({cool_secs[0]:.1f} s) -> 4.5 mm ({tc_thick:.1f} s) [{tc_thick/cool_secs[0]:.2f}x]")

    dfm_items = [
        "Uniform wall\n(within ±15%)",
        "Draft angle\n(1–2°)",
        "Rib ratio\n(0.5–0.6 t)",
        "Corner fillet\n(R ≥ 0.5 t)",
        "Gate location\n(weld avoidance)",
        "No undercuts\n(flash control)",
    ]
    score_before = np.array([2, 3, 2, 2, 3, 3])
    score_after = np.array([5, 5, 5, 4, 5, 4])

    print("\n=== Injection DFM 6-Item Defect Checklist (Metering Plate, /30 pts) ===")
    for item, sb, sa in zip(dfm_items, score_before, score_after):
        flat = item.replace("\n", " ")
        print(f"  {flat:28s} : Initial {sb}/5 -> Improved {sa}/5 (+{sa-sb})")
    print(f"  Total : Initial {score_before.sum()}/30 ({score_before.sum()/30*100:.1f}%) -> Improved {score_after.sum()}/30 ({score_after.sum()/30*100:.1f}%)")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 5.1), facecolor="#FFFFFF")
    for ax in (ax1, ax2):
        ax.set_facecolor("#FFFFFF")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="y", color="#e2e8f0", linestyle="--", linewidth=0.8)

    labels = [p["name"] for p in parts]
    colors = [p["color"] for p in parts]
    x = np.arange(len(parts))
    bars = ax1.bar(x, clamp_tfs, width=0.52, color=colors, alpha=0.92, label="Design clamping force (SF=1.15)")

    for bar, tf_val, press_val in zip(bars, clamp_tfs, [p["press_tf"] for p in parts]):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            tf_val * 0.45,
            f"{tf_val:.1f} tf\n(Rec. {press_val} tf)",
            ha="center",
            va="center",
            fontsize=8.1,
            fontweight="bold",
            color="#FFFFFF",
        )

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.6, color="#334155")
    ax1.set_ylabel("Design Clamping Force F_clamp (tf)", fontsize=10, color="#0052A5")
    ax1.set_ylim(0, max(clamp_tfs) * 1.32)
    ax1.set_title("Clamping Force & Cooling Time by Part", fontsize=11.3, fontweight="bold", pad=12, color="#0f172a")

    ax1_r = ax1.twinx()
    ax1_r.spines["top"].set_visible(False)
    ax1_r.plot(x, cool_secs, color="#dc2626", marker="o", markersize=8, lw=2.2, linestyle="-", label="Estimated cooling time (s)")
    for xi, tc in zip(x, cool_secs):
        ax1_r.text(xi, tc + 1.65, f"{tc:.1f} s", ha="center", va="center", fontsize=8.8, color="#dc2626", fontweight="bold",
                   bbox=dict(boxstyle="round,pad=0.2", facecolor="#FFFFFF", edgecolor="#fecaca", lw=0.9))
    ax1_r.set_ylabel("Minimum Cooling Time t_cool (s)", fontsize=10, color="#dc2626")
    ax1_r.set_ylim(0, max(cool_secs) * 1.30)

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1_r.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor="#cbd5e1", fontsize=8.2)

    y = np.arange(len(dfm_items))
    h_bar = 0.34
    ax2.grid(axis="x", color="#e2e8f0", linestyle="--", linewidth=0.8)
    ax2.grid(axis="y", visible=False)
    b_bef = ax2.barh(y - h_bar / 2, score_before, height=h_bar, color="#94a3b8", label=f"Initial ({score_before.sum()}/30 pts)")
    b_aft = ax2.barh(y + h_bar / 2, score_after, height=h_bar, color="#0052A5", label=f"Improved ({score_after.sum()}/30 pts)")

    for bar in b_bef:
        w = bar.get_width()
        ax2.text(w + 0.1, bar.get_y() + bar.get_height() / 2, f"{int(w)}", va="center", ha="left", fontsize=8.5, color="#475569", fontweight="bold")
    for bar in b_aft:
        w = bar.get_width()
        ax2.text(w + 0.1, bar.get_y() + bar.get_height() / 2, f"{int(w)}", va="center", ha="left", fontsize=8.5, color="#0052A5", fontweight="bold")

    ax2.set_yticks(y)
    ax2.set_yticklabels(dfm_items, fontsize=8.6, color="#334155")
    ax2.set_ylim(len(dfm_items) - 0.1, -0.75)
    ax2.set_xlabel("DFM Score (5-pt scale)", fontsize=10, color="#334155")
    ax2.set_xlim(0, 5.8)
    ax2.set_title("Metering Plate DFM 6-Item Defect Audit", fontsize=11.3, fontweight="bold", pad=26, color="#0f172a")
    ax2.legend(loc="lower center", bbox_to_anchor=(0.5, 1.00), ncol=2, frameon=True, facecolor="#FFFFFF", edgecolor="#cbd5e1", fontsize=8.2)

    fig.suptitle(
        "Biosystems Injection Molding: Clamping Force, Cooling Time & DFM Evaluation",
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
