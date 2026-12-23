# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 유동수 (Dongsoo Ryu). All rights reserved.
#   - 소속 (Affiliation) : 전북대학교 생물산업기계공학과
#   - 성명 (Author)      : 유동수 (Dongsoo Ryu)
#   - 이메일 (Contact)   : ryudongsoo@jbnu.ac.kr
#   - 교과목 (Course)    : 생물산업기계공작법 (Bioindustrial Mechanical Technology)
# =============================================================================

"""
2주차 실습 02: 뜨임(Tempering) 온도에 따른 경도(HRC) vs 충격인성 상충 곡선
[교육용 개략 모델 / Conceptual Textbook Curve]
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PNG = Path(__file__).resolve().parent / "lab02_heat_treatment_tradeoff.png"


def main() -> None:
    # 근사 경험식 검증 (UTS ≈ 3.45 × HB)
    hb_samples = np.array([150, 200, 250, 300])
    uts_est = 3.45 * hb_samples
    for hb, uts in zip(hb_samples, uts_est):
        print(f"HB={hb} -> est. UTS ≈ {uts:.0f} MPa")

    temp_c = np.linspace(150, 650, 120)
    hrc = 61.0 - 0.068 * (temp_c - 150) + 0.000018 * (temp_c - 150) ** 2
    toughness_j = 14.0 + 76.0 / (1.0 + np.exp(-(temp_c - 430.0) / 70.0))

    fig, ax1 = plt.subplots(figsize=(9.5, 5.2), facecolor="#FFFFFF")
    ax1.set_facecolor("#FFFFFF")
    ln1 = ax1.plot(temp_c, hrc, color="#0052A5", lw=2.8, label="경도 (HRC)")
    ax1.set_xlabel("뜨임 온도 Tempering Temperature (°C)", fontsize=11, fontweight="bold")
    ax1.set_ylabel("경도 Hardness (HRC)", fontsize=11, fontweight="bold", color="#0052A5")
    ax1.tick_params(axis="y", labelcolor="#0052A5")
    ax1.set_ylim(20, 68)
    ax1.grid(True, color="#e2e8f0", lw=0.7)

    ax2 = ax1.twinx()
    ln2 = ax2.plot(temp_c, toughness_j, color="#dc2626", lw=2.6, ls="--", label="충격인성 (상대값, J)")
    ax2.set_ylabel("충격인성 Impact Toughness (J, 예시)", fontsize=11, fontweight="bold", color="#dc2626")
    ax2.tick_params(axis="y", labelcolor="#dc2626")
    ax2.set_ylim(0, 105)

    ax1.axvspan(450, 560, color="#dbeafe", alpha=0.45)
    ax1.text(505, 63.5, "조질(Q&T)\n최적 균형 구간", ha="center", fontsize=9.2, fontweight="bold", color="#1e3a8a")

    lines = ln1 + ln2
    ax1.legend(lines, [l.get_label() for l in lines], loc="center left", frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=10)
    ax1.set_title("탄소강 뜨임 온도에 따른 경도-인성 상충관계 (교육용 개념 곡선)", fontsize=13.2, fontweight="bold", color="#0f172a", pad=12)
    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)

    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
