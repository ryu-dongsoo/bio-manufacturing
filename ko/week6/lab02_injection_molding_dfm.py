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
6주차 실습 02: 정밀 파종기 배종판·방제기 노즐 하우징 사출 형체력·냉각시간 추정 및 DFM 점검
[교육용 가정 모델 / Model-Based Example]
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Malgun Gothic", "Hancom Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
OUT_PNG = HERE / "lab02_injection_molding_dfm.png"


def calc_clamping_force(a_single_mm2: float, n_cav: int, a_runner_mm2: float, p_cav_mpa: float, sf: float = 1.15) -> dict:
    """투영면적과 캐비티 내압 기반 사출 형체력 계산 (안전율 SF 적용)"""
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
    """평판 1차원 과도 열전도 식 기반 최소 냉각시간(s) 추정"""
    ratio = (4.0 / np.pi) * ((t_melt - t_mold) / (t_eject - t_mold))
    return (t_mm ** 2) / ((np.pi ** 2) * alpha_mm2_s) * np.log(ratio)


def main() -> None:
    parts = [
        {
            "name": "정밀 파종기\n배종판 (POM)",
            "short": "정밀 파종기 배종판",
            "resin": "POM (결정성, 수축률 2.0%)",
            "t_mm": 3.0,
            "a_single_mm2": float(np.pi * (90.0 ** 2)),  # Ø180 mm 원판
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
            "name": "방제기 노즐\n하우징 (PA66-GF30)",
            "short": "방제기 노즐 하우징",
            "resin": "PA66-GF30 (결정성, 수축률 0.7%)",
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
            "name": "센서 방수 케이스\n(PC/ABS)",
            "short": "센서 방수 케이스",
            "resin": "PC/ABS (비정질, 수축률 0.5%)",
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

    print("=== 6주차 실습 02: 사출 형체력·냉각시간 추정 (안전율 SF = 1.15) ===")
    clamp_tfs = []
    cool_secs = []
    for p in parts:
        cf = calc_clamping_force(p["a_single_mm2"], p["n_cav"], p["a_runner_mm2"], p["p_cav_mpa"], sf=1.15)
        tc = calc_cooling_time(p["t_mm"], p["alpha"], p["t_melt"], p["t_mold"], p["t_eject"])
        clamp_tfs.append(cf["f_design_tf"])
        cool_secs.append(tc)
        print(f"\n[{p['short']} | {p['resin']}]")
        print(f"  캐비티 수 = {p['n_cav']} | 총 투영면적 A_proj = {cf['a_proj_cm2']:.1f} cm² | 내압 P_cav = {p['p_cav_mpa']:.0f} MPa")
        print(f"  기본 형체력 = {cf['f_raw_kn']:.1f} kN | 설계 형체력(×1.15) = {cf['f_design_kn']:.1f} kN ({cf['f_design_tf']:.1f} tf)")
        print(f"  권장 사출기 = {p['press_tf']} tf 급 | 살두께 t = {p['t_mm']:.1f} mm | 추정 냉각시간 = {tc:.1f} s")

    # 살두께 증가 영향 확인 (정밀 파종기 배종판 t = 3.0 -> 4.5 mm)
    tc_thick = calc_cooling_time(4.5, 0.085, 205.0, 80.0, 115.0)
    print(f"\n[살두께 민감도] 배종판 t: 3.0 mm ({cool_secs[0]:.1f} s) → 4.5 mm ({tc_thick:.1f} s) [{tc_thick/cool_secs[0]:.2f}배 증가]")

    # 사출 DFM 6항목 결함 점검표 (배종판 초기 설계안 vs 개선 설계안, 항목당 5점 만점 / 총 30점)
    dfm_items = [
        "균일 살두께\n(±15% 이내)",
        "구배각 확보\n(1~2°)",
        "리브 두께비\n(0.5~0.6 t)",
        "모서리 필렛\n(R ≥ 0.5 t)",
        "게이트 배치\n(웰드라인 회피)",
        "언더컷 회피\n(플래시 억제)",
    ]
    score_before = np.array([2, 3, 2, 2, 3, 3])
    score_after = np.array([5, 5, 5, 4, 5, 4])

    print("\n=== 사출 DFM 6항목 점검표 (정밀 파종기 배종판, 5점 만점 / 총 30점) ===")
    for item, sb, sa in zip(dfm_items, score_before, score_after):
        flat = item.replace("\n", " ")
        print(f"  {flat:22s} : 초기 {sb}/5 → 개선 {sa}/5 (+{sa-sb})")
    print(f"  총점 : 초기 {score_before.sum()}/30 ({score_before.sum()/30*100:.1f}%) → 개선 {score_after.sum()}/30 ({score_after.sum()/30*100:.1f}%)")

    # 시각화 (순백 배경 #FFFFFF, 2분할 패널, 텍스트 겹침 방지)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 5.1), facecolor="#FFFFFF")
    for ax in (ax1, ax2):
        ax.set_facecolor("#FFFFFF")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="y", color="#e2e8f0", linestyle="--", linewidth=0.8)

    # 좌측 패널: 설계 형체력 (막대) + 추정 냉각시간 (보조축 마커)
    labels = [p["name"] for p in parts]
    colors = [p["color"] for p in parts]
    x = np.arange(len(parts))
    bars = ax1.bar(x, clamp_tfs, width=0.52, color=colors, alpha=0.92, label="설계 형체력 (SF=1.15)")

    for bar, tf_val, press_val in zip(bars, clamp_tfs, [p["press_tf"] for p in parts]):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            tf_val * 0.45,
            f"{tf_val:.1f} tf\n(권장 {press_val} tf)",
            ha="center",
            va="center",
            fontsize=8.2,
            fontweight="bold",
            color="#FFFFFF",
        )

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.8, color="#334155")
    ax1.set_ylabel("설계 형체력 F_clamp (tf)", fontsize=10, color="#0052A5")
    ax1.set_ylim(0, max(clamp_tfs) * 1.32)
    ax1.set_title("부품별 사출 형체력 및 냉각시간 추정", fontsize=11.3, fontweight="bold", pad=12, color="#0f172a")

    ax1_r = ax1.twinx()
    ax1_r.spines["top"].set_visible(False)
    ax1_r.plot(x, cool_secs, color="#dc2626", marker="o", markersize=8, lw=2.2, linestyle="-", label="추정 냉각시간 (s)")
    for xi, tc in zip(x, cool_secs):
        ax1_r.text(xi, tc + 1.65, f"{tc:.1f} s", ha="center", va="center", fontsize=8.8, color="#dc2626", fontweight="bold",
                   bbox=dict(boxstyle="round,pad=0.2", facecolor="#FFFFFF", edgecolor="#fecaca", lw=0.9))
    ax1_r.set_ylabel("최소 냉각시간 t_cool (s)", fontsize=10, color="#dc2626")
    ax1_r.set_ylim(0, max(cool_secs) * 1.30)

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1_r.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor="#cbd5e1", fontsize=8.3)

    # 우측 패널: DFM 6항목 개선 전·후 수평 막대 비교
    y = np.arange(len(dfm_items))
    h_bar = 0.34
    ax2.grid(axis="x", color="#e2e8f0", linestyle="--", linewidth=0.8)
    ax2.grid(axis="y", visible=False)
    b_bef = ax2.barh(y - h_bar / 2, score_before, height=h_bar, color="#94a3b8", label=f"초기 설계 ({score_before.sum()}/30점)")
    b_aft = ax2.barh(y + h_bar / 2, score_after, height=h_bar, color="#0052A5", label=f"DFM 개선 ({score_after.sum()}/30점)")

    for bar in b_bef:
        w = bar.get_width()
        ax2.text(w + 0.1, bar.get_y() + bar.get_height() / 2, f"{int(w)}", va="center", ha="left", fontsize=8.5, color="#475569", fontweight="bold")
    for bar in b_aft:
        w = bar.get_width()
        ax2.text(w + 0.1, bar.get_y() + bar.get_height() / 2, f"{int(w)}", va="center", ha="left", fontsize=8.5, color="#0052A5", fontweight="bold")

    ax2.set_yticks(y)
    ax2.set_yticklabels(dfm_items, fontsize=8.6, color="#334155")
    ax2.set_ylim(len(dfm_items) - 0.1, -0.75)
    ax2.set_xlabel("DFM 평가 점수 (5점 만점)", fontsize=10, color="#334155")
    ax2.set_xlim(0, 5.8)
    ax2.set_title("정밀 파종기 배종판 DFM 6항목 결함 점검", fontsize=11.3, fontweight="bold", pad=26, color="#0f172a")
    ax2.legend(loc="lower center", bbox_to_anchor=(0.5, 1.00), ncol=2, frameon=True, facecolor="#FFFFFF", edgecolor="#cbd5e1", fontsize=8.3)

    fig.suptitle(
        "생물산업기계 플라스틱 사출성형: 형체력·냉각시간 및 DFM 개선 평가",
        fontsize=12.8,
        fontweight="bold",
        color="#0f172a",
        y=0.98,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.savefig(OUT_PNG, dpi=160, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\n그래프 저장 완료: {OUT_PNG}")


if __name__ == "__main__":
    main()
