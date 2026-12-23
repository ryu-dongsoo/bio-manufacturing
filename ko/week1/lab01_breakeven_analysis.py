# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 유동수 (Dongsoo Ryu). All rights reserved.
#   - 소속 (Affiliation) : 전북대학교 생물산업기계공학과
#                          (Dept. of Biosystems Machinery Engineering,
#                           Jeonbuk National University)
#   - 성명 (Author)      : 유동수 (Dongsoo Ryu)
#   - 이메일 (Contact)   : ryudongsoo@jbnu.ac.kr
#   - 교과목 (Course)    : 생물산업기계공작법 (Bioindustrial Mechanical Technology)
# =============================================================================

"""
1주차 실습 01: 제조공정 손익분기점 분석 (AM vs CNC vs 사출금형)
[교육용 가정 모델 / Model-Based Example]
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE.parents[1] / "assets" / "process_cost_params.csv"
OUT_PNG = HERE / "lab01_breakeven_analysis.png"


def main() -> None:
    df = pd.read_csv(CSV_PATH).set_index("process_id")
    f_am, v_am = float(df.loc["AM", "fixed_cost_krw"]), float(df.loc["AM", "variable_cost_krw"])
    f_cnc, v_cnc = float(df.loc["CNC", "fixed_cost_krw"]), float(df.loc["CNC", "variable_cost_krw"])
    f_mold, v_mold = float(df.loc["MOLD", "fixed_cost_krw"]), float(df.loc["MOLD", "variable_cost_krw"])

    q_be1 = (f_cnc - f_am) / (v_am - v_cnc)
    q_be2 = (f_mold - f_cnc) / (v_cnc - v_mold)
    c_be1 = f_am / q_be1 + v_am
    c_be2 = f_cnc / q_be2 + v_cnc

    print(f"Q_BE1 (AM <-> CNC)   : {q_be1:,.1f} ea  | Unit cost: {c_be1:,.0f} KRW")
    print(f"Q_BE2 (CNC <-> MOLD) : {q_be2:,.1f} ea  | Unit cost: {c_be2:,.0f} KRW")

    q = np.logspace(1, 5, 400)
    c_am = f_am / q + v_am
    c_cnc = f_cnc / q + v_cnc
    c_mold = f_mold / q + v_mold

    fig, ax = plt.subplots(figsize=(9.5, 5.4), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.plot(q, c_am / 1000, color="#64748b", lw=2.3, ls="--", label="3D 프린팅 (AM)")
    ax.plot(q, c_cnc / 1000, color="#0052A5", lw=2.6, label="CNC 절삭가공")
    ax.plot(q, c_mold / 1000, color="#0d9488", lw=2.5, label="사출금형 성형")

    ax.scatter([q_be1, q_be2], [c_be1 / 1000, c_be2 / 1000], color="#dc2626", s=65, zorder=5)
    ax.annotate(
        f"Q_BE1 ≈ {q_be1:.0f}개\n(AM → CNC 전환)",
        xy=(q_be1, c_be1 / 1000),
        xytext=(q_be1 * 1.45, c_be1 / 1000 + 6.5),
        fontsize=9.5,
        fontweight="bold",
        color="#1e293b",
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.3),
    )
    ax.annotate(
        f"Q_BE2 ≈ {q_be2:,.0f}개\n(CNC → 사출 전환)",
        xy=(q_be2, c_be2 / 1000),
        xytext=(q_be2 * 0.16, c_be2 / 1000 - 4.0),
        fontsize=9.5,
        fontweight="bold",
        color="#1e293b",
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.3),
    )

    ax.set_xscale("log")
    ax.set_xlim(10, 100_000)
    ax.set_ylim(0, 26)
    ax.set_xlabel("연간 생산량 Q (개, Log Scale)", fontsize=11, fontweight="bold")
    ax.set_ylabel("단위 제조원가 C(Q) (천 원 / 개)", fontsize=11, fontweight="bold")
    ax.set_title("생산량에 따른 제조공정 손익분기점 곡선 (센서 브래킷 예시)", fontsize=13.5, fontweight="bold", color="#0f172a", pad=12)
    ax.grid(True, which="both", color="#e2e8f0", lw=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=10)

    fig.tight_layout()
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
