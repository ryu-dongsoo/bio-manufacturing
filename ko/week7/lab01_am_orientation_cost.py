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
7주차 실습 01: 적층 방향·적층 높이·소재별 3D 프린팅 제작비 및 출력 시간 비교
대상 부품: 경량 농기계 초음파 센서 브래킷
[교육용 가정 모델 / Model-Based Example]
"""

import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
OUT_PNG = HERE / "lab01_am_orientation_cost.png"

# 부품 형상 가정 (경량 센서 브래킷, 외형 90 × 55 × 40 mm)
V_PART_CM3 = 42.0       # 전체 형상 체적 (cm³)
V_SHELL_CM3 = 18.0      # 외벽·상하단 솔리드 체적 (cm³)
INFILL_RATIO = 0.35     # 내부 격자 채움률 (35%)
V_EFF_CM3 = V_SHELL_CM3 + INFILL_RATIO * (V_PART_CM3 - V_SHELL_CM3)

# 적층 방향별 Z높이 및 서포트 비율 (수평 0° / 경사 45° / 수직 90°)
ORIENTATIONS = {
    0:  {"label": "0° (수평)", "z_height_mm": 40.0, "support_ratio": 0.08},
    45: {"label": "45° (경사)", "z_height_mm": 67.2, "support_ratio": 0.22},
    90: {"label": "90° (수직)", "z_height_mm": 90.0, "support_ratio": 0.35},
}

# 적층 높이별 유량 계수 (0.20 mm 기준 정규화)
LAYER_HEIGHTS = {
    0.12: 0.65,
    0.20: 1.00,
    0.28: 1.28,
}

# 소재별 교육용 가정 물성 및 원가 변수
MATERIALS = {
    "PLA":   {"density": 1.24, "price_krw_g": 28.0,  "flow_cm3_h": 10.5, "mach_krw_h": 3500.0, "z_strength_ratio": 0.58},
    "PETG":  {"density": 1.27, "price_krw_g": 34.0,  "flow_cm3_h": 8.8,  "mach_krw_h": 3800.0, "z_strength_ratio": 0.68},
    "PA-CF": {"density": 1.15, "price_krw_g": 115.0, "flow_cm3_h": 6.5,  "mach_krw_h": 5500.0, "z_strength_ratio": 0.78},
}

SETUP_TIME_H = 0.25         # 예열·베드 레벨링 준비 시간 (15분)
LAYER_OVERHEAD_S = 2.0      # 층 전환당 이동·냉각 대기 시간 (초)
POST_BASE_KRW = 1200.0      # 기본 외관 검수·후처리비 (원)
POST_SUP_KRW_CM3 = 250.0    # 서포트 부피당 제거 인건비 (원/cm³)


def compute_table() -> pd.DataFrame:
    rows = []
    for mat_name, mp in MATERIALS.items():
        for orient_deg, op in ORIENTATIONS.items():
            v_sup = V_PART_CM3 * op["support_ratio"]
            v_total = V_EFF_CM3 + v_sup
            for lh_mm, flow_factor in LAYER_HEIGHTS.items():
                n_layers = math.ceil(op["z_height_mm"] / lh_mm)
                q_eff = mp["flow_cm3_h"] * flow_factor
                t_print_h = (v_total / q_eff) + (n_layers * LAYER_OVERHEAD_S / 3600.0)
                t_total_h = SETUP_TIME_H + t_print_h

                mass_g = v_total * mp["density"]
                c_mat = mass_g * mp["price_krw_g"]
                c_mach = t_total_h * mp["mach_krw_h"]
                c_post = POST_BASE_KRW + v_sup * POST_SUP_KRW_CM3
                c_total = c_mat + c_mach + c_post

                rows.append({
                    "material": mat_name,
                    "orientation_deg": orient_deg,
                    "layer_height_mm": lh_mm,
                    "layers": n_layers,
                    "support_cm3": round(v_sup, 2),
                    "mass_g": round(mass_g, 1),
                    "print_time_h": round(t_print_h, 2),
                    "total_time_h": round(t_total_h, 2),
                    "mat_cost_krw": round(c_mat),
                    "mach_cost_krw": round(c_mach),
                    "post_cost_krw": round(c_post),
                    "total_cost_krw": round(c_total),
                    "z_strength_ratio": mp["z_strength_ratio"],
                })
    return pd.DataFrame(rows)


def make_plot(df: pd.DataFrame) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.6), facecolor="#FFFFFF")
    fig.patch.set_facecolor("#FFFFFF")

    # 패널 A: 적층 높이 0.20 mm 기준 소재 × 적층 방향 총 제작비 (누적 막대)
    sub_a = df[df["layer_height_mm"] == 0.20].copy()
    mats = list(MATERIALS.keys())
    orients = [0, 45, 90]
    x = np.arange(len(mats))
    w = 0.25

    c_mat_color = "#0052A5"
    c_mach_color = "#0D9488"
    c_post_color = "#F59E0B"

    for i, deg in enumerate(orients):
        xpos = x + (i - 1) * (w + 0.02)
        d = sub_a[sub_a["orientation_deg"] == deg].set_index("material").loc[mats]
        m_vals = d["mat_cost_krw"].values / 1000.0
        mc_vals = d["mach_cost_krw"].values / 1000.0
        p_vals = d["post_cost_krw"].values / 1000.0
        totals = d["total_cost_krw"].values / 1000.0

        ax1.bar(xpos, m_vals, width=w, color=c_mat_color, label="재료비" if i == 0 else "")
        ax1.bar(xpos, mc_vals, width=w, bottom=m_vals, color=c_mach_color, label="장비비" if i == 0 else "")
        ax1.bar(xpos, p_vals, width=w, bottom=m_vals + mc_vals, color=c_post_color, label="후처리비" if i == 0 else "")

        for xp, tot in zip(xpos, totals):
            ax1.text(xp, tot + 0.9, f"{tot:.1f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#0F172A")
            ax1.text(xp, 0.7, f"{deg}°", ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#FFFFFF")

    ax1.set_xticks(x)
    ax1.set_xticklabels(mats, fontsize=10.5, fontweight="bold")
    ax1.set_ylabel("총 제작비 (천 원 / 개)", fontsize=10.5, fontweight="bold")
    ax1.set_ylim(0, 56)
    ax1.set_title("(a) 소재·적층 방향별 총 제작비 (적층 높이 0.20 mm)", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax1.grid(axis="y", color="#E2E8F0", lw=0.7)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.8, ncol=3)

    # 패널 B: PETG 기준 적층 높이 × 적층 방향 총 출력 시간 (다중 막대)
    sub_b = df[df["material"] == "PETG"].copy()
    lhs = [0.12, 0.20, 0.28]
    colors_b = ["#003366", "#0052A5", "#38BDF8"]
    xb = np.arange(len(orients))

    for j, lh in enumerate(lhs):
        xpos = xb + (j - 1) * (w + 0.02)
        d = sub_b[sub_b["layer_height_mm"] == lh].set_index("orientation_deg").loc[orients]
        vals = d["total_time_h"].values
        bars = ax2.bar(xpos, vals, width=w, color=colors_b[j], label=f"적층 높이 {lh:.2f} mm")
        for bar, v in zip(bars, vals):
            ax2.text(bar.get_x() + bar.get_width() / 2.0, v + 0.16, f"{v:.2f}h", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#0F172A")

    ax2.set_xticks(xb)
    ax2.set_xticklabels([ORIENTATIONS[o]["label"] for o in orients], fontsize=10.2, fontweight="bold")
    ax2.set_ylabel("총 작업 시간 (예열 0.25 h 포함, h)", fontsize=10.5, fontweight="bold")
    ax2.set_ylim(0, 10.6)
    ax2.set_title("(b) PETG 적층 방향·적층 높이별 총 작업 시간", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax2.grid(axis="y", color="#E2E8F0", lw=0.7)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper left", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.8)

    fig.suptitle("경량 농기계 센서 브래킷 FDM 공정 변수별 제작비·시간 비교 [교육용 가정 모델]", fontsize=13.2, fontweight="bold", color="#0F172A", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)


def main() -> None:
    df = compute_table()
    print(f"[부품 기준] 유효 재료 체적 V_eff = {V_EFF_CM3:.2f} cm³ (외벽 {V_SHELL_CM3:.1f} cm³, 채움률 {INFILL_RATIO*100:.0f}%)")
    print("\n=== 적층 높이 0.20 mm 요약 비교표 (9개 조합) ===")
    s20 = df[df["layer_height_mm"] == 0.20][
        ["material", "orientation_deg", "support_cm3", "mass_g", "total_time_h", "mat_cost_krw", "mach_cost_krw", "post_cost_krw", "total_cost_krw"]
    ]
    print(s20.to_string(index=False))

    print("\n=== PETG 전체 조합 요약 (9개 조합) ===")
    sp = df[df["material"] == "PETG"][
        ["orientation_deg", "layer_height_mm", "layers", "support_cm3", "total_time_h", "total_cost_krw"]
    ]
    print(sp.to_string(index=False))

    print("\n=== 최저가 / 최고가 조합 (전체 27개) ===")
    c_min = df.loc[df["total_cost_krw"].idxmin()]
    c_max = df.loc[df["total_cost_krw"].idxmax()]
    print(f"최저 제작비: {c_min['material']} / {c_min['orientation_deg']}° / {c_min['layer_height_mm']:.2f} mm → {c_min['total_cost_krw']:,}원 ({c_min['total_time_h']:.2f} h)")
    print(f"최고 제작비: {c_max['material']} / {c_max['orientation_deg']}° / {c_max['layer_height_mm']:.2f} mm → {c_max['total_cost_krw']:,}원 ({c_max['total_time_h']:.2f} h)")

    make_plot(df)
    print(f"\nSaved: {OUT_PNG}")


if __name__ == "__main__":
    main()
