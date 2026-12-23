# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 유동수 (Dongsoo Ryu). All rights reserved.
#   - 소속 (Affiliation) : 전북대학교 생물산업기계공학과
#   - 성명 (Author)      : 유동수 (Dongsoo Ryu)
#   - 이메일 (Contact)   : ryudongsoo@jbnu.ac.kr
#   - 교과목 (Course)    : 생물산업기계공작법 (Bioindustrial Mechanical Technology)
# =============================================================================

"""
1주차 실습 02: 생물산업기계 부품 3종 DFM 5문항 정량 비교
[교육용 평가 예시 / Educational Scoring Example]
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PNG = Path(__file__).resolve().parent / "lab02_dfm_checklist_scorer.png"


def main() -> None:
    criteria = ["Q1. 대칭·단순성", "Q2. 공차 타당성", "Q3. 공정 적합성", "Q4. 검사 가능성", "Q5. 안전·친환경"]
    parts = {
        "센서 브래킷 (AM 10개)": [4.5, 4.0, 5.0, 3.5, 4.0],
        "정밀 파종기 배종판 (사출 5,000개)": [4.0, 4.0, 4.5, 4.5, 4.5],
        "제초로봇 구동축 (CNC 200개)": [5.0, 3.5, 4.0, 5.0, 3.5],
    }
    colors = ["#0052A5", "#0d9488", "#64748b"]

    x = np.arange(len(criteria))
    w = 0.25

    fig, ax = plt.subplots(figsize=(9.6, 5.0), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    for idx, (label, vals) in enumerate(parts.items()):
        bars = ax.bar(x + (idx - 1) * w, vals, width=w, color=colors[idx], label=f"{label} (평균 {np.mean(vals):.2f})")
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.08, f"{b.get_height():.1f}", ha="center", fontsize=8.3, color="#334155")

    ax.set_xticks(x)
    ax.set_xticklabels(criteria, fontsize=10, fontweight="bold")
    ax.set_ylim(0, 5.7)
    ax.set_ylabel("DFM 점수 (5점 만점)", fontsize=11, fontweight="bold")
    ax.set_title("생물산업기계 부품 3종 DFM 5문항 체크리스트 비교 (예시)", fontsize=13.5, fontweight="bold", color="#0f172a", pad=12)
    ax.grid(axis="y", color="#e2e8f0", lw=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=9.2, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3)

    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF", bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
