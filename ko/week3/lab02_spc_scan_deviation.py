# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 유동수 (Dongsoo Ryu). All rights reserved.
#   - 소속 (Affiliation) : 전북대학교 생물산업기계공학과
#   - 성명 (Author)      : 유동수 (Dongsoo Ryu)
#   - 이메일 (Contact)   : ryudongsoo@jbnu.ac.kr
#   - 교과목 (Course)    : 생물산업기계공작법 (Bioindustrial Mechanical Technology)
# =============================================================================

"""
3주차 실습 02: 3D 광학스캔 편차 데이터 기반 SPC 관리도 및 Cp/Cpk 공정능력 분석
[시뮬레이션 예제 데이터 안내]: assets/week03_scan_deviations.csv는 교육용 모의 데이터(seed=202703)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
import numpy as np
import pandas as pd

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_CSV = REPO_ROOT / "assets" / "week03_scan_deviations.csv"
OUT_PNG = Path(__file__).resolve().parent / "lab02_spc_scan_deviation.png"


def main() -> None:
    df = pd.read_csv(DATA_CSV)
    vals = df["measured_mm"].to_numpy(dtype=float)

    # Ø50 g6 규격 한계 (ISO 286-2)
    lsl, target, usl = 49.975, 49.983, 49.991

    n_total = len(vals)
    x_bar = float(np.mean(vals))
    s_std = float(np.std(vals, ddof=1))

    cp = (usl - lsl) / (6.0 * s_std)
    cpu = (usl - x_bar) / (3.0 * s_std)
    cpl = (x_bar - lsl) / (3.0 * s_std)
    cpk = min(cpu, cpl)

    # 부분군(n=5) X-bar & R 관리도 상수 (A2=0.577)
    grouped = df.groupby("subgroup")["measured_mm"]
    sg_mean = grouped.mean().to_numpy()
    sg_range = (grouped.max() - grouped.min()).to_numpy()
    sg_ids = grouped.mean().index.to_numpy()

    x_dbar = float(np.mean(sg_mean))
    r_bar = float(np.mean(sg_range))
    a2 = 0.577
    ucl_x = x_dbar + a2 * r_bar
    lcl_x = x_dbar - a2 * r_bar

    out_spec = int(np.sum((vals < lsl) | (vals > usl)))
    out_ctrl = int(np.sum((sg_mean > ucl_x) | (sg_mean < lcl_x)))

    print("=== [시뮬레이션 예제 데이터] Ø50 g6 축 3D 광학스캔 SPC 분석 ===")
    print(f"데이터 출처    : {DATA_CSV.name} (n={n_total}, 12개 부분군 × 5개, seed=202703)")
    print(f"규격 한계      : LSL={lsl:.3f} mm | 목표={target:.3f} mm | USL={usl:.3f} mm")
    print(f"표본 통계      : 평균={x_bar:.5f} mm | 표준편차(s)={s_std:.5f} mm ({s_std*1000:.2f} µm)")
    print(f"최소 / 최대    : {vals.min():.4f} mm / {vals.max():.4f} mm")
    print(f"공정능력 지수  : Cp={cp:.3f} | Cpu={cpu:.3f} | Cpl={cpl:.3f} | Cpk={cpk:.3f}")
    print(f"X-bar 관리한계 : LCL={lcl_x:.5f} | CL={x_dbar:.5f} | UCL={ucl_x:.5f} mm (R̄={r_bar*1000:.2f} µm)")
    print(f"규격 이탈 수   : {out_spec}개 / 관리한계 이탈 부분군: {out_ctrl}개")

    # 2분할 그래프 (순수 흰색 배경 #FFFFFF)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.6), facecolor="#FFFFFF")
    fig.subplots_adjust(wspace=0.25, top=0.81, bottom=0.15, left=0.10, right=0.97)

    # 좌측 패널: 부분군 X-bar 관리도
    ax1.set_facecolor("#FFFFFF")
    ax1.plot(sg_ids, sg_mean, marker="o", color="#0052A5", lw=2.0, markersize=6, label="부분군 평균 (X̄)")
    ooc_mask = (sg_mean > ucl_x) | (sg_mean < lcl_x)
    if np.any(ooc_mask):
        ax1.scatter(sg_ids[ooc_mask], sg_mean[ooc_mask], color="#dc2626", s=72, zorder=5, label="관리한계 이탈")

    ax1.axhline(x_dbar, color="#0f172a", lw=1.2, ls="-", label=f"CL ({x_dbar:.4f})")
    ax1.axhline(ucl_x, color="#dc2626", lw=1.5, ls="--", label=f"UCL ({ucl_x:.4f})")
    ax1.axhline(lcl_x, color="#dc2626", lw=1.5, ls="--", label=f"LCL ({lcl_x:.4f})")
    ax1.axhline(target, color="#0d9488", lw=1.1, ls=":", label=f"목표값 ({target:.3f})")

    ax1.set_xticks(sg_ids)
    ax1.set_xlabel("부분군 번호 (Subgroup, n=5)", fontsize=10.5, fontweight="bold")
    ax1.set_ylabel("외경 평균 (mm)", fontsize=10.5, fontweight="bold")
    ax1.set_title("부분군 X̄ 관리도 (공정 이동 감시)", fontsize=11.5, fontweight="bold", color="#0f172a", pad=12)
    ax1.set_ylim(min(lcl_x, sg_mean.min()) - 0.0018, max(ucl_x, sg_mean.max()) + 0.0030)
    ax1.ticklabel_format(axis="y", useOffset=False, style="plain")
    ax1.yaxis.set_major_formatter(FormatStrFormatter("%.4f"))
    ax1.grid(True, color="#e2e8f0", lw=0.7)
    ax1.legend(loc="upper left", ncol=2, fontsize=7.8, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # 우측 패널: 히스토그램 및 공정능력(Cp/Cpk)
    ax2.set_facecolor("#FFFFFF")
    bins = np.linspace(49.974, 49.992, 13)
    ax2.hist(vals, bins=bins, density=True, color="#93c5fd", edgecolor="#0052A5", alpha=0.82, label="실측 모의 분포 (n=60)")

    x_grid = np.linspace(49.9735, 49.9925, 300)
    pdf = (1.0 / (s_std * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x_grid - x_bar) / s_std) ** 2)
    ax2.plot(x_grid, pdf, color="#0052A5", lw=2.3, label="정규분포 근사선")

    ax2.axvline(lsl, color="#dc2626", lw=2.0, ls="--", label="LSL / USL")
    ax2.axvline(usl, color="#dc2626", lw=2.0, ls="--")
    ax2.axvline(target, color="#0d9488", lw=1.4, ls=":", label="목표값 (49.983)")
    ax2.axvline(x_bar, color="#0f172a", lw=1.4, ls="-.", label=f"표본평균 ({x_bar:.4f})")

    info_text = f"Cp  = {cp:.3f}\nCpk = {cpk:.3f}\ns   = {s_std*1000:.2f} µm"
    ax2.text(
        0.04, 0.94, info_text, transform=ax2.transAxes,
        va="top", ha="left", fontsize=9.2, fontweight="bold", color="#1e3a8a",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#eff6ff", edgecolor="#93c5fd", lw=1.0),
    )

    ax2.set_xlim(49.9735, 49.9925)
    ax2.set_xticks([49.975, 49.979, 49.983, 49.987, 49.991])
    ax2.xaxis.set_major_formatter(FormatStrFormatter("%.3f"))
    ax2.set_ylim(0, max(pdf.max(), 220) * 1.28)
    ax2.set_xlabel("측정 외경 (mm)", fontsize=10.5, fontweight="bold")
    ax2.set_ylabel("확률 밀도", fontsize=10.5, fontweight="bold")
    ax2.set_title("히스토그램 및 규격 대비 공정능력", fontsize=11.5, fontweight="bold", color="#0f172a", pad=12)
    ax2.grid(True, color="#e2e8f0", lw=0.7)
    ax2.legend(loc="upper right", fontsize=7.8, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Ø50 g6 축 3D 광학스캔 SPC 분석 (교육용 시뮬레이션 예제 데이터)", fontsize=13.2, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\n저장 완료: {OUT_PNG}")


if __name__ == "__main__":
    main()
