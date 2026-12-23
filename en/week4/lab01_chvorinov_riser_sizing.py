# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu. All rights reserved.
#   - Affiliation : Department of Biosystems Machinery Engineering, Jeonbuk National University
#   - Author      : Dongsoo Ryu
#   - Contact     : ryudongsoo@jbnu.ac.kr
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 04 Lab 01: Cylindrical Riser Sizing & Shrinkage Allowance via Chvorinov's Rule
- Targets: 4 tractor transmission cover / flange / hub boss / pump casing geometries
- Baseline: C = 1.5 min/cm² (gray cast iron, green sand), n = 2, safety factor SF = 1.2, H = D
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
OUT_PNG = HERE / "lab01_chvorinov_riser_sizing.png"

# Chvorinov constant (representative value for gray cast iron in green sand)
C_MOLD = 1.5         # min/cm²
N_EXP = 2.0          # exponent n
SAFETY_FACTOR = 1.2  # modulus safety factor (M_r / M_c ≥ 1.2)


def rect_plate_va(length: float, width: float, thickness: float) -> tuple[float, float]:
    """Return volume (cm³) and surface area (cm²) of a rectangular plate."""
    v = length * width * thickness
    a = 2.0 * (length * width + length * thickness + width * thickness)
    return v, a


def solid_cyl_va(diameter: float, height: float) -> tuple[float, float]:
    """Return volume (cm³) and surface area (cm²) of a solid cylinder."""
    r = diameter / 2.0
    v = np.pi * r**2 * height
    a = 2.0 * np.pi * r**2 + 2.0 * np.pi * r * height
    return v, a


def hollow_cyl_va(outer_d: float, inner_d: float, height: float) -> tuple[float, float]:
    """Return volume (cm³) and surface area (cm²) of a hollow flange ring."""
    ro = outer_d / 2.0
    ri = inner_d / 2.0
    v = np.pi * (ro**2 - ri**2) * height
    a = 2.0 * np.pi * (ro**2 - ri**2) + 2.0 * np.pi * (ro + ri) * height
    return v, a


def chvorinov_time(modulus_cm: float, c_val: float = C_MOLD, n_val: float = N_EXP) -> float:
    """Compute Chvorinov solidification time t = C * M^n (min)."""
    return c_val * (modulus_cm ** n_val)


def main() -> None:
    parts = [
        {"name": "Gearbox Cover Plate", "short": "Cover Plate", "shape": "32×24×2.0 cm plate",
         "va": rect_plate_va(32.0, 24.0, 2.0)},
        {"name": "Pump Casing Sidewall", "short": "Casing Wall", "shape": "28×20×2.8 cm plate",
         "va": rect_plate_va(28.0, 20.0, 2.8)},
        {"name": "Gearbox Flange Ring", "short": "Flange Ring", "shape": "OD24/ID12×5.0 cm ring",
         "va": hollow_cyl_va(24.0, 12.0, 5.0)},
        {"name": "Flanged Hub Boss", "short": "Hub Boss", "shape": "D12×10.0 cm cylinder",
         "va": solid_cyl_va(12.0, 10.0)},
    ]

    rows = []
    for p in parts:
        v_cm3, a_cm2 = p["va"]
        m_c = v_cm3 / a_cm2
        t_c = chvorinov_time(m_c)

        # Target riser modulus (safety factor SF = 1.2)
        m_r = SAFETY_FACTOR * m_c
        t_r = chvorinov_time(m_r)

        # Conservative condition: all-surface-cooled cylinder (H = D) -> M_r = D/6 -> D = 6 * M_r
        d_all_cm = 6.0 * m_r
        v_r_all_cm3 = (np.pi / 4.0) * (d_all_cm ** 3)
        ratio_all = (v_r_all_cm3 / v_cm3) * 100.0

        # Reference condition: bottom-insulated top riser (H = D, side+top cooled) -> M_r = D/5
        d_top_cm = 5.0 * m_r

        rows.append({
            "Part": p["name"],
            "short": p["short"],
            "Shape": p["shape"],
            "V_cm3": v_cm3,
            "A_cm2": a_cm2,
            "M_c_cm": m_c,
            "t_c_min": t_c,
            "M_r_cm": m_r,
            "t_r_min": t_r,
            "D_all_mm": d_all_cm * 10.0,
            "D_top_mm": d_top_cm * 10.0,
            "V_r_cm3": v_r_all_cm3,
            "yield_ratio_pct": ratio_all,
        })

    df = pd.DataFrame(rows)
    print("=" * 88)
    print(f"[Chvorinov Solidification & Riser Sizing] C = {C_MOLD} min/cm², n = {N_EXP:.0f}, SF = {SAFETY_FACTOR}, H = D")
    print("=" * 88)
    for _, r in df.iterrows():
        print(
            f"- {r['Part']} ({r['Shape']})\n"
            f"    V = {r['V_cm3']:.1f} cm³, A = {r['A_cm2']:.1f} cm², M_c = {r['M_c_cm']:.3f} cm, t_c = {r['t_c_min']:.2f} min\n"
            f"    Target M_r = {r['M_r_cm']:.3f} cm, t_r = {r['t_r_min']:.2f} min ({r['t_r_min']/r['t_c_min']:.2f}×)\n"
            f"    All-surface cooled (M_r=D/6): D = H = {r['D_all_mm']:.1f} mm, V_r = {r['V_r_cm3']:.1f} cm³ ({r['yield_ratio_pct']:.1f}% of casting)\n"
            f"    Bottom-insulated (M_r=D/5): D = H = {r['D_top_mm']:.1f} mm"
        )

    # Patternmaker linear shrinkage allowance (Target: Flange Ring OD=240.0 mm, ID=120.0 mm, H=50.0 mm)
    print("\n" + "=" * 88)
    print("[Pattern Linear Shrinkage Allowance] Final Part: OD = 240.0 mm, ID = 120.0 mm, H = 50.0 mm")
    print("=" * 88)
    shrink_table = [
        ("Gray Iron (GC250)", 1.0),
        ("Ductile Iron (GCD450)", 1.0),
        ("Aluminum Alloy (AC4C)", 1.3),
        ("Cast Steel (SC450)", 2.0),
    ]
    for alloy, pct in shrink_table:
        f = 1.0 + pct / 100.0
        print(f"- {alloy:22s} ({pct:.1f}%): OD = {240.0*f:.2f} mm, ID = {120.0*f:.2f} mm, H = {50.0*f:.2f} mm")

    # 2-panel visualization (pure white #FFFFFF background)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.4), facecolor="#FFFFFF")
    fig.subplots_adjust(left=0.07, right=0.97, top=0.84, bottom=0.16, wspace=0.28)

    # Left panel: Chvorinov curve & casting/riser points
    m_grid = np.linspace(0.0, 2.55, 200)
    t_curve = chvorinov_time(m_grid)
    ax1.set_facecolor("#FFFFFF")
    ax1.plot(m_grid, t_curve, color="#0052A5", lw=2.4, label="Chvorinov curve: t = 1.5·M²")
    ax1.scatter(df["M_c_cm"], df["t_c_min"], s=72, color="#0052A5", zorder=5,
                edgecolor="#FFFFFF", linewidth=1.2, label="Casting shape (M_c, t_c)")
    ax1.scatter(df["M_r_cm"], df["t_r_min"], s=78, marker="D", color="#0d9488", zorder=6,
                edgecolor="#FFFFFF", linewidth=1.2, label="Riser target (1.2·M_c, 1.44·t_c)")

    cast_offsets = [(-52, 26), (-94, 42), (-82, 70), (-108, 26)]
    riser_offsets = [(12, -16), (12, -16), (12, -14), (-64, 18)]
    for i, r in df.iterrows():
        ax1.annotate("", xy=(r["M_r_cm"], r["t_r_min"]), xytext=(r["M_c_cm"], r["t_c_min"]),
                     arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.0, ls="--"))
        ax1.annotate(f"{r['short']}\n({r['t_c_min']:.2f} min)",
                     xy=(r["M_c_cm"], r["t_c_min"]), xytext=cast_offsets[i],
                     textcoords="offset points", fontsize=7.7, color="#0f172a", fontweight="bold",
                     bbox=dict(boxstyle="round,pad=0.18", fc="#FFFFFF", ec="#cbd5e1", lw=0.6, alpha=0.92),
                     arrowprops=dict(arrowstyle="-", color="#94a3b8", lw=0.7))
        ax1.annotate(f"{r['t_r_min']:.2f} min",
                     xy=(r["M_r_cm"], r["t_r_min"]), xytext=riser_offsets[i],
                     textcoords="offset points", fontsize=7.8, color="#0f766e", fontweight="bold")

    ax1.set_xlim(0.45, 2.55)
    ax1.set_ylim(0.0, 9.6)
    ax1.set_xlabel("Modulus M = V / A (cm)", fontsize=10.2, fontweight="bold", color="#0f172a")
    ax1.set_ylabel("Solidification Time t (min)", fontsize=10.2, fontweight="bold", color="#0f172a")
    ax1.set_title("Chvorinov Curve & Riser Design Shift", fontsize=11.4, fontweight="bold", pad=12, color="#0f172a")
    ax1.grid(True, linestyle=":", color="#cbd5e1", alpha=0.85)
    ax1.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    # Right panel: Casting vs riser modulus & optimal diameter D = H
    ax2.set_facecolor("#FFFFFF")
    x = np.arange(len(df))
    w = 0.36
    b1 = ax2.bar(x - w / 2, df["M_c_cm"], width=w, color="#0052A5", label="Casting modulus M_c")
    b2 = ax2.bar(x + w / 2, df["M_r_cm"], width=w, color="#0d9488", label="Riser modulus M_r (1.2×M_c)")

    for bar in b1:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + 0.04, f"{h:.2f}",
                 ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#0052A5")
    for bar, d_mm in zip(b2, df["D_all_mm"]):
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + 0.04, f"{h:.2f}\n(D={d_mm:.0f}mm)",
                 ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#0f766e")

    ax2.set_xticks(x)
    ax2.set_xticklabels(df["short"], fontsize=9.1, fontweight="bold", color="#0f172a")
    ax2.set_ylim(0.0, 2.85)
    ax2.set_ylabel("Modulus M = V / A (cm)", fontsize=10.2, fontweight="bold", color="#0f172a")
    ax2.set_title("Modulus Comparison & Riser Diameter (H = D, All-Surface)", fontsize=10.9, fontweight="bold", pad=12, color="#0f172a")
    ax2.grid(True, axis="y", linestyle=":", color="#cbd5e1", alpha=0.85)
    ax2.legend(loc="upper left", fontsize=8.4, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    fig.suptitle(
        "Week 04 Lab 01: Chvorinov Solidification Time & Cylindrical Riser Sizing (C = 1.5 min/cm², n = 2, SF = 1.2)",
        fontsize=12.1, fontweight="bold", color="#0f172a", y=0.95
    )
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\n[Saved] {OUT_PNG}")


if __name__ == "__main__":
    main()
