# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 유동수 (Dongsoo Ryu). All rights reserved.
#   - 소속 (Affiliation) : 전북대학교 생물산업기계공학과
#   - 성명 (Author)      : 유동수 (Dongsoo Ryu)
#   - 이메일 (Contact)   : ryudongsoo@jbnu.ac.kr
#   - 교과목 (Course)    : 생물산업기계공작법 (Bioindustrial Mechanical Technology)
# =============================================================================

"""
3주차 실습 01: ISO 구멍기준식 끼워맞춤(H7/g6·k6·p6) 및 축방향 공차 누적(Worst-Case vs RSS)
대상: 트랙터 변속기 구동축-베어링-스페이서 조립체 (기준 직경 Ø50 mm, KS B ISO 286-2)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PNG = Path(__file__).resolve().parent / "lab01_tolerance_stackup.png"


def main() -> None:
    # 1. KS/ISO 286-2 기준 Ø50 mm (30 초과 ~ 50 mm 이하) 구멍기준식 끼워맞춤 (단위: µm)
    nominal_d = 50.000
    hole_h7 = (0.0, 25.0)  # (EI, ES)
    shafts = {
        "g6 (틈새)": (-25.0, -9.0),     # (ei, es)
        "k6 (중간)": (2.0, 18.0),
        "p6 (억지)": (26.0, 42.0),
    }

    print("=== [1] Ø50 mm 구멍기준식(H7) 끼워맞춤 틈새·죔새 계산 ===")
    print(f"구멍 H7: {nominal_d + hole_h7[0]/1000:.3f} ~ {nominal_d + hole_h7[1]/1000:.3f} mm (EI=0, ES=+25 µm)")
    fit_results = {}
    for label, (ei, es) in shafts.items():
        c_min = hole_h7[0] - es
        c_max = hole_h7[1] - ei
        c_mid = 0.5 * (c_min + c_max)
        fit_results[label] = (c_min, c_max, c_mid)
        print(
            f"  H7/{label}: 축 {nominal_d + ei/1000:.3f}~{nominal_d + es/1000:.3f} mm "
            f"| 최소 틈새={c_min:+.1f} µm, 최대 틈새={c_max:+.1f} µm, 평균={c_mid:+.1f} µm"
        )

    # 2. 트랙터 변속기 구동축-베어링-스페이서 축방향 공차 누적 (단위: mm)
    # 간극 G = L_하우징 - (L_베어링A + L_스페이서 + L_기어허브 + L_베어링B)
    parts = [
        ("하우징 내폭 (+)", 120.000, 0.040, +1),
        ("베어링 A 폭 (-)", 25.000, 0.020, -1),
        ("스페이서 폭 (-)", 45.000, 0.030, -1),
        ("기어 허브 폭 (-)", 30.000, 0.025, -1),
        ("베어링 B 폭 (-)", 19.850, 0.020, -1),
    ]

    g_nom = sum(sign * nom for _, nom, _, sign in parts)
    t_wc = sum(tol for _, _, tol, _ in parts)
    t_rss = float(np.sqrt(sum(tol ** 2 for _, _, tol, _ in parts)))
    reduction_pct = (1.0 - t_rss / t_wc) * 100.0

    # 각 부품 공차 = ±3σ 가정 시 표준편차
    sigma_rss = t_rss / 3.0

    print("\n=== [2] 축방향 조립 간극 공차 누적 (Worst-Case vs RSS) ===")
    for name, nom, tol, sign in parts:
        print(f"  {name:14s}: {nom:7.3f} ± {tol:.3f} mm")
    print(f"  명목 축방향 간극 G_nom = {g_nom:+.4f} mm ({g_nom*1000:+.1f} µm)")
    print(
        f"  최악 조건(Worst-Case): ±{t_wc:.4f} mm (±{t_wc*1000:.1f} µm) "
        f"→ [{g_nom - t_wc:+.4f}, {g_nom + t_wc:+.4f}] mm"
    )
    print(
        f"  통계 누적(RSS, ±3σ) : ±{t_rss:.4f} mm (±{t_rss*1000:.1f} µm) "
        f"→ [{g_nom - t_rss:+.4f}, {g_nom + t_rss:+.4f}] mm"
    )
    print(f"  RSS 공차폭 감소율    : {reduction_pct:.1f}%")

    # 3. 2분할 그래프 생성 (순수 흰색 배경 #FFFFFF)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.6), facecolor="#FFFFFF")
    fig.subplots_adjust(wspace=0.28, top=0.81, bottom=0.15, left=0.11, right=0.97)

    # 좌측 패널: Ø50 H7 및 g6/k6/p6 공차역 비교
    ax1.set_facecolor("#FFFFFF")
    y_pos = [3, 2, 1, 0]
    zone_names = ["H7 (구멍)", "g6 (축·틈새)", "k6 (축·중간)", "p6 (축·억지)"]
    zone_ranges = [hole_h7, shafts["g6 (틈새)"], shafts["k6 (중간)"], shafts["p6 (억지)"]]
    zone_colors = ["#0052A5", "#0d9488", "#d97706", "#dc2626"]

    ax1.axvline(0, color="#0f172a", lw=1.2, ls="--", label="기준치수선 (0 µm)")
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
    ax1.set_yticklabels(zone_names, fontsize=9.5, fontweight="bold")
    ax1.set_xlim(-46, 52)
    ax1.set_xlabel("기준치수 대비 편차 (µm)", fontsize=10.5, fontweight="bold")
    ax1.set_title("Ø50 mm 구멍기준식 끼워맞춤 공차역 (ISO 286-2)", fontsize=11.5, fontweight="bold", color="#0f172a", pad=10)
    ax1.grid(axis="x", color="#e2e8f0", lw=0.7)
    ax1.legend(loc="lower left", fontsize=8.8, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # 우측 패널: 축방향 간극 Worst-Case vs RSS 정규분포
    ax2.set_facecolor("#FFFFFF")
    x = np.linspace(-0.02, 0.32, 400)
    pdf = (1.0 / (sigma_rss * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x - g_nom) / sigma_rss) ** 2)

    ax2.plot(x, pdf, color="#0052A5", lw=2.5, label=f"RSS 정규분포 (σ={sigma_rss*1000:.1f} µm)")
    mask_rss = (x >= g_nom - t_rss) & (x <= g_nom + t_rss)
    ax2.fill_between(x[mask_rss], pdf[mask_rss], color="#bae6fd", alpha=0.65, label=f"RSS ±3σ (±{t_rss*1000:.1f} µm)")

    ax2.axvline(g_nom, color="#0f172a", lw=1.2, ls=":")
    ax2.axvline(g_nom - t_wc, color="#dc2626", lw=1.8, ls="--", label=f"Worst-Case (±{t_wc*1000:.1f} µm)")
    ax2.axvline(g_nom + t_wc, color="#dc2626", lw=1.8, ls="--")

    y_top = pdf.max()
    ax2.text(g_nom, y_top * 1.04, f"명목 {g_nom:.3f} mm", ha="center", fontsize=8.8, fontweight="bold", color="#0f172a")
    ax2.text(g_nom - t_wc + 0.004, y_top * 0.56, f"WC 최소\n{g_nom-t_wc:.3f}", ha="left", fontsize=8.5, color="#b91c1c", fontweight="bold")
    ax2.text(g_nom + t_wc - 0.004, y_top * 0.56, f"WC 최대\n{g_nom+t_wc:.3f}", ha="right", fontsize=8.5, color="#b91c1c", fontweight="bold")

    ax2.set_ylim(0, y_top * 1.40)
    ax2.set_xlim(-0.02, 0.32)
    ax2.set_xlabel("축방향 조립 간극 G (mm)", fontsize=10.5, fontweight="bold")
    ax2.set_ylabel("확률 밀도", fontsize=10.5, fontweight="bold")
    ax2.set_title("구동축 조립체 공차 누적: Worst-Case vs RSS", fontsize=11.5, fontweight="bold", color="#0f172a", pad=12)
    ax2.grid(True, color="#e2e8f0", lw=0.7)
    ax2.legend(loc="upper center", ncol=2, fontsize=8.0, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("트랙터 변속기 구동축-베어링 조립체 끼워맞춤 및 공차 누적 분석", fontsize=13.5, fontweight="bold", color="#0f172a", y=0.95)
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\n저장 완료: {OUT_PNG}")


if __name__ == "__main__":
    main()
