# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 Dongsoo Ryu. All rights reserved.
#   - Affiliation : Dept. of Biosystems Machinery Engineering, JBNU
#   - Author      : Dongsoo Ryu
#   - Contact     : ryudongsoo@jbnu.ac.kr
#   - Course      : Bioindustrial Mechanical Technology
# =============================================================================

"""
Week 05 Lab 02: Al 6061 Direct Extrusion Load/Pressure & SS275 Flat Rolling Max Draft/Load
- Equations: Kalpakjian 8th Ed. extrusion p = k * ln(A0/Af), max draft Δh_max = μ² * R
- Material Data: Standard textbook reference ranges (Al 6061 / low-carbon steel SS275)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PNG = Path(__file__).resolve().parent / "lab02_extrusion_rolling_calc.png"


def main() -> None:
    # ------------------------------------------------------------------
    # Part A: Al 6061 Direct Extrusion for Greenhouse / Ag-Machinery Frame
    # ------------------------------------------------------------------
    d_billet = 0.120  # m (120 mm)
    a0_ext = (np.pi / 4.0) * d_billet**2  # m^2
    r_target = 16.0   # representative extrusion ratio R = A0 / Af
    af_target = a0_ext / r_target
    v_ram = 0.005     # m/s (5 mm/s)
    eta_ext = 0.80

    # Temperature-dependent extrusion constant k (textbook reference, MPa)
    k_400 = 220.0
    k_450 = 175.0
    k_500 = 130.0

    r_arr = np.linspace(4.0, 40.0, 200)
    f_400 = (k_400 * np.log(r_arr) * 1e6 * a0_ext) / 1e6
    f_450 = (k_450 * np.log(r_arr) * 1e6 * a0_ext) / 1e6
    f_500 = (k_500 * np.log(r_arr) * 1e6 * a0_ext) / 1e6

    # Representative case (450C, R=16)
    p_450 = k_450 * np.log(r_target)                 # MPa
    f_450_target = (p_450 * 1e6 * a0_ext) / 1e6      # MN
    pw_450_kw = (f_450_target * 1e6 * v_ram) / (eta_ext * 1000.0)

    print("=== Week 05 Lab 02A: Al 6061 Direct Extrusion ===")
    print(f"Billet D0={d_billet*1000:.1f} mm, A0={a0_ext*1e6:.1f} mm^2, R={r_target:.0f}, Af={af_target*1e6:.1f} mm^2")
    for temp_c, k_val in [(400, k_400), (450, k_450), (500, k_500)]:
        p_val = k_val * np.log(r_target)
        f_val = (p_val * 1e6 * a0_ext) / 1e6
        print(f"  T={temp_c}C (k={k_val:.0f} MPa): p={p_val:.2f} MPa, F={f_val:.3f} MN ({f_val*1000/9.80665:.1f} tonf)")
    print(f"  Power at 450C (v={v_ram*1000:.1f} mm/s, eta={eta_ext:.2f}) = {pw_450_kw:.2f} kW")

    # ------------------------------------------------------------------
    # Part B: Low-Carbon Steel (SS275) Flat Rolling Max Draft, Force & Power
    # ------------------------------------------------------------------
    r_roll = 0.250    # m (250 mm, Ø500 mm roll)
    width = 0.600     # m (600 mm width)
    h0 = 0.008        # m (8.0 mm)
    hf = 0.006        # m (6.0 mm)
    dh = h0 - hf      # m (2.0 mm, 25% reduction)
    mu_roll = 0.10
    rpm = 60.0

    dh_max = (mu_roll**2) * r_roll  # m
    bite_ok = dh <= dh_max
    bite_angle_deg = np.degrees(np.arccos(1.0 - dh / (2.0 * r_roll)))
    contact_l = np.sqrt(r_roll * dh)
    eps_roll = np.log(h0 / hf)

    # SS275 annealed low-carbon steel textbook reference (K=530 MPa, n=0.26)
    k_steel = 530.0
    n_steel = 0.26
    y_avg = (k_steel * (eps_roll**n_steel)) / (n_steel + 1.0)  # MPa

    # Basic roll force F = L * w * Y_avg and friction-adjusted reference
    f_roll_mn = (contact_l * width * y_avg * 1e6) / 1e6
    h_avg = 0.5 * (h0 + hf)
    f_roll_fric_mn = f_roll_mn * (1.0 + (mu_roll * contact_l) / (2.0 * h_avg))

    # Torque per roll T = F * (L / 2), total power for 2 rolls P = 2 * T * omega
    omega = 2.0 * np.pi * rpm / 60.0
    torque_knm = (f_roll_mn * 1e6 * (contact_l / 2.0)) / 1000.0
    power_roll_kw = 2.0 * (torque_knm * 1000.0) * omega / 1000.0
    v_roll = omega * r_roll

    print("\n=== Week 05 Lab 02B: SS275 Flat Rolling ===")
    print(f"R={r_roll*1000:.0f} mm, w={width*1000:.0f} mm, h0={h0*1000:.1f} mm -> hf={hf*1000:.1f} mm (dh={dh*1000:.2f} mm)")
    print(f"mu={mu_roll:.2f} -> dh_max={dh_max*1000:.2f} mm (Bite OK: {bite_ok}), alpha={bite_angle_deg:.2f} deg")
    print(f"Contact length L={contact_l*1000:.2f} mm, true strain eps={eps_roll:.4f}, Y_avg={y_avg:.2f} MPa")
    print(f"Roll force (basic) F={f_roll_mn:.3f} MN, (with friction term)={f_roll_fric_mn:.3f} MN")
    print(f"Torque per roll T={torque_knm:.2f} kN*m, Total power (2 rolls, {rpm:.0f} rpm)={power_roll_kw:.1f} kW, v_r={v_roll:.2f} m/s")

    # ------------------------------------------------------------------
    # Plot (solid white #FFFFFF, 2-panel)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.2), facecolor="#FFFFFF")
    for ax in (ax1, ax2):
        ax.set_facecolor("#FFFFFF")
        ax.grid(True, color="#e2e8f0", lw=0.8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    # Left panel: Al 6061 direct extrusion load
    ax1.plot(r_arr, f_400, color="#1e3a8a", lw=2.3, ls=":", label="400°C (k=220 MPa)")
    ax1.plot(r_arr, f_450, color="#0052A5", lw=2.7, label="450°C ref (k=175 MPa)")
    ax1.plot(r_arr, f_500, color="#0d9488", lw=2.3, ls="--", label="500°C (k=130 MPa)")
    ax1.axvline(r_target, color="#64748b", lw=1.2, ls="-.")
    ax1.scatter([r_target], [f_450_target], color="#0052A5", s=65, zorder=5)
    ax1.annotate(
        f"R={r_target:.0f} (450°C)\np={p_450:.1f} MPa\nF={f_450_target:.2f} MN",
        xy=(r_target, f_450_target),
        xytext=(21.0, f_450_target - 2.35),
        fontsize=8.6,
        fontweight="bold",
        color="#0052A5",
        arrowprops=dict(arrowstyle="->", color="#0052A5", lw=1.2),
    )

    ax1.set_title("Al 6061 Direct Extrusion Load vs Ratio (Ø120 mm)", fontsize=11.4, fontweight="bold", color="#0f172a", pad=10)
    ax1.set_xlabel("Extrusion Ratio (R = A₀ / A_f)", fontsize=10.2, fontweight="bold")
    ax1.set_ylabel("Extrusion Load (MN)", fontsize=10.2, fontweight="bold")
    ax1.set_xlim(4.0, 40.0)
    ax1.set_ylim(0.0, 10.5)
    ax1.legend(loc="upper left", frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=8.9)

    # Right panel: flat rolling max draft (Δh_max = μ² * R)
    mu_arr = np.linspace(0.04, 0.20, 150)
    ax2.plot(mu_arr, (mu_arr**2) * 150.0, color="#0d9488", lw=2.2, ls="--", label="R = 150 mm")
    ax2.plot(mu_arr, (mu_arr**2) * 250.0, color="#0052A5", lw=2.7, label="R = 250 mm (ref)")
    ax2.plot(mu_arr, (mu_arr**2) * 350.0, color="#1e3a8a", lw=2.2, ls=":", label="R = 350 mm")
    ax2.axhline(dh * 1000.0, color="#dc2626", lw=1.4, ls="-.", label="Target draft Δh = 2.0 mm")
    ax2.scatter([mu_roll], [dh_max * 1000.0], color="#0052A5", s=65, zorder=5)
    ax2.annotate(
        f"Bite OK (μ={mu_roll:.2f})\nΔh_max={dh_max*1000:.2f} mm",
        xy=(mu_roll, dh_max * 1000.0),
        xytext=(0.055, 5.2),
        fontsize=8.6,
        fontweight="bold",
        color="#0052A5",
        arrowprops=dict(arrowstyle="->", color="#0052A5", lw=1.2),
    )

    ax2.set_title("Max Rolling Draft vs Friction (Δh_max = μ²R)", fontsize=11.4, fontweight="bold", color="#0f172a", pad=10)
    ax2.set_xlabel("Friction Coefficient (μ)", fontsize=10.2, fontweight="bold")
    ax2.set_ylabel("Max Draft (mm)", fontsize=10.2, fontweight="bold")
    ax2.set_xlim(0.04, 0.20)
    ax2.set_ylim(0.0, 14.5)
    ax2.legend(loc="upper left", frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=8.8)

    fig.suptitle(
        "Al 6061 Extrusion & SS275 Flat Rolling Process Limits (Textbook Reference)",
        fontsize=12.6,
        fontweight="bold",
        color="#0f172a",
        y=0.98,
    )
    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.93))
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\nSaved: {OUT_PNG}")


if __name__ == "__main__":
    main()
