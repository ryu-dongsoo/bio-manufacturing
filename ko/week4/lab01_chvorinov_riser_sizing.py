# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 유동수 (Dongsoo Ryu). All rights reserved.
#   - 소속 (Affiliation) : 전북대학교 생물산업기계공학과
#   - 성명 (Author)      : 유동수 (Dongsoo Ryu)
#   - 이메일 (Contact)   : ryudongsoo@jbnu.ac.kr
#   - 교과목 (Course)    : 생물산업기계공작법 (Bioindustrial Mechanical Technology)
# =============================================================================

"""
4주차 실습 01: Chvorinov 응고시간 법칙 기반 원통형 라이저 최적 치수 및 수축여유 계산
- 대상: 트랙터 변속기 커버·플랜지·허브 보스·관개 펌프 측벽 주물 4종
- 기준: C = 1.5 min/cm² (회주철 생형사형), n = 2, 안전계수 SF = 1.2, 원통형 라이저 H = D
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
OUT_PNG = HERE / "lab01_chvorinov_riser_sizing.png"

# Chvorinov 법칙 상수 (생형사형 회주철 기준 대표값)
C_MOLD = 1.5      # min/cm²
N_EXP = 2.0       # 지수 n
SAFETY_FACTOR = 1.2  # 모듈러스 안전계수 (M_r / M_c ≥ 1.2)


def rect_plate_va(length: float, width: float, thickness: float) -> tuple[float, float]:
    """직육면체 평판의 체적(cm³)과 표면적(cm²) 반환"""
    v = length * width * thickness
    a = 2.0 * (length * width + length * thickness + width * thickness)
    return v, a


def solid_cyl_va(diameter: float, height: float) -> tuple[float, float]:
    """중실 원통의 체적(cm³)과 표면적(cm²) 반환"""
    r = diameter / 2.0
    v = np.pi * r**2 * height
    a = 2.0 * np.pi * r**2 + 2.0 * np.pi * r * height
    return v, a


def hollow_cyl_va(outer_d: float, inner_d: float, height: float) -> tuple[float, float]:
    """중공 원통(플랜지 링)의 체적(cm³)과 표면적(cm²) 반환"""
    ro = outer_d / 2.0
    ri = inner_d / 2.0
    v = np.pi * (ro**2 - ri**2) * height
    a = 2.0 * np.pi * (ro**2 - ri**2) + 2.0 * np.pi * (ro + ri) * height
    return v, a


def chvorinov_time(modulus_cm: float, c_val: float = C_MOLD, n_val: float = N_EXP) -> float:
    """Chvorinov 응고시간 t = C * M^n (min)"""
    return c_val * (modulus_cm ** n_val)


def main() -> None:
    parts = [
        {"name": "변속기 평판 커버", "short": "평판 커버", "shape": "32×24×2.0 cm 평판",
         "va": rect_plate_va(32.0, 24.0, 2.0)},
        {"name": "펌프 케이싱 측벽", "short": "케이싱 측벽", "shape": "28×20×2.8 cm 리브판",
         "va": rect_plate_va(28.0, 20.0, 2.8)},
        {"name": "변속기 플랜지 링", "short": "플랜지 링", "shape": "OD24/ID12×5.0 cm 링",
         "va": hollow_cyl_va(24.0, 12.0, 5.0)},
        {"name": "플랜지 허브 보스", "short": "허브 보스", "shape": "D12×10.0 cm 원통",
         "va": solid_cyl_va(12.0, 10.0)},
    ]

    rows = []
    for p in parts:
        v_cm3, a_cm2 = p["va"]
        m_c = v_cm3 / a_cm2
        t_c = chvorinov_time(m_c)

        # 목표 라이저 모듈러스 (안전계수 SF = 1.2)
        m_r = SAFETY_FACTOR * m_c
        t_r = chvorinov_time(m_r)

        # 보수적 조건: 전 표면 냉각 원통(H = D) -> M_r = D/6 -> D = 6 * M_r
        d_all_cm = 6.0 * m_r
        v_r_all_cm3 = (np.pi / 4.0) * (d_all_cm ** 3)
        ratio_all = (v_r_all_cm3 / v_cm3) * 100.0

        # 참고 조건: 바닥 단열 접촉 상부 라이저(H = D, 측면+상면 냉각) -> M_r = D/5 -> D = 5 * M_r
        d_top_cm = 5.0 * m_r

        rows.append({
            "부품": p["name"],
            "short": p["short"],
            "형상(cm)": p["shape"],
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
    print(f"[Chvorinov 응고시간 및 라이저 최적 치수] C = {C_MOLD} min/cm², n = {N_EXP:.0f}, SF = {SAFETY_FACTOR}, H = D")
    print("=" * 88)
    for _, r in df.iterrows():
        print(
            f"- {r['부품']} ({r['형상(cm)']})\n"
            f"    V = {r['V_cm3']:.1f} cm³, A = {r['A_cm2']:.1f} cm², M_c = {r['M_c_cm']:.3f} cm, t_c = {r['t_c_min']:.2f} min\n"
            f"    목표 M_r = {r['M_r_cm']:.3f} cm, t_r = {r['t_r_min']:.2f} min ({r['t_r_min']/r['t_c_min']:.2f}배)\n"
            f"    전 표면 냉각(M_r=D/6): D = H = {r['D_all_mm']:.1f} mm, V_r = {r['V_r_cm3']:.1f} cm³ (주물 대비 {r['yield_ratio_pct']:.1f}%)\n"
            f"    바닥 단열 접촉(M_r=D/5): D = H = {r['D_top_mm']:.1f} mm"
        )

    # 모형 선형 수축여유 계산 (대상: 변속기 플랜지 링 OD=240.0 mm, ID=120.0 mm, H=50.0 mm)
    print("\n" + "=" * 88)
    print("[목형 선형 수축여유 계산] 기준 완성 치수: OD = 240.0 mm, ID = 120.0 mm, H = 50.0 mm")
    print("=" * 88)
    shrink_table = [
        ("회주철 (GC250)", 1.0),
        ("구상흑연주철 (GCD450)", 1.0),
        ("알루미늄 합금 (AC4C)", 1.3),
        ("주강 (SC450)", 2.0),
    ]
    for alloy, pct in shrink_table:
        f = 1.0 + pct / 100.0
        print(f"- {alloy:20s} ({pct:.1f}%): OD = {240.0*f:.2f} mm, ID = {120.0*f:.2f} mm, H = {50.0*f:.2f} mm")

    # 2패널 시각화 (#FFFFFF 순백 배경)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.4), facecolor="#FFFFFF")
    fig.subplots_adjust(left=0.07, right=0.97, top=0.84, bottom=0.16, wspace=0.28)

    # 좌측 패널: Chvorinov 곡선 및 주물/라이저 응고시간
    m_grid = np.linspace(0.0, 2.55, 200)
    t_curve = chvorinov_time(m_grid)
    ax1.set_facecolor("#FFFFFF")
    ax1.plot(m_grid, t_curve, color="#0052A5", lw=2.4, label="Chvorinov 곡선: t = 1.5·M²")
    ax1.scatter(df["M_c_cm"], df["t_c_min"], s=72, color="#0052A5", zorder=5,
                edgecolor="#FFFFFF", linewidth=1.2, label="주물 형상 (M_c, t_c)")
    ax1.scatter(df["M_r_cm"], df["t_r_min"], s=78, marker="D", color="#0d9488", zorder=6,
                edgecolor="#FFFFFF", linewidth=1.2, label="라이저 설계점 (1.2·M_c, 1.44·t_c)")

    # 부품 연결 화살표 및 라벨 (겹침 방지 수동 오프셋 + 안내선)
    cast_offsets = [(-50, 26), (-92, 42), (-78, 70), (-106, 26)]
    riser_offsets = [(12, -16), (12, -16), (12, -14), (-64, 18)]
    for i, r in df.iterrows():
        ax1.annotate("", xy=(r["M_r_cm"], r["t_r_min"]), xytext=(r["M_c_cm"], r["t_c_min"]),
                     arrowprops=dict(arrowstyle="->", color="#64748b", lw=1.0, ls="--"))
        ax1.annotate(f"{r['short']}\n({r['t_c_min']:.2f}분)",
                     xy=(r["M_c_cm"], r["t_c_min"]), xytext=cast_offsets[i],
                     textcoords="offset points", fontsize=7.8, color="#0f172a", fontweight="bold",
                     bbox=dict(boxstyle="round,pad=0.18", fc="#FFFFFF", ec="#cbd5e1", lw=0.6, alpha=0.92),
                     arrowprops=dict(arrowstyle="-", color="#94a3b8", lw=0.7))
        ax1.annotate(f"{r['t_r_min']:.2f}분",
                     xy=(r["M_r_cm"], r["t_r_min"]), xytext=riser_offsets[i],
                     textcoords="offset points", fontsize=7.8, color="#0f766e", fontweight="bold")

    ax1.set_xlim(0.45, 2.55)
    ax1.set_ylim(0.0, 9.6)
    ax1.set_xlabel("모듈러스 M = V / A (cm)", fontsize=10.2, fontweight="bold", color="#0f172a")
    ax1.set_ylabel("응고시간 t (min)", fontsize=10.2, fontweight="bold", color="#0f172a")
    ax1.set_title("Chvorinov 응고시간 곡선 및 라이저 이동", fontsize=11.4, fontweight="bold", pad=12, color="#0f172a")
    ax1.grid(True, linestyle=":", color="#cbd5e1", alpha=0.85)
    ax1.legend(loc="upper left", fontsize=8.3, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    # 우측 패널: 주물 모듈러스 vs 라이저 모듈러스 및 최적 직경 D=H
    ax2.set_facecolor("#FFFFFF")
    x = np.arange(len(df))
    w = 0.36
    b1 = ax2.bar(x - w / 2, df["M_c_cm"], width=w, color="#0052A5", label="주물 모듈러스 M_c")
    b2 = ax2.bar(x + w / 2, df["M_r_cm"], width=w, color="#0d9488", label="라이저 모듈러스 M_r (1.2×M_c)")

    for bar in b1:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + 0.04, f"{h:.2f}",
                 ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#0052A5")
    for bar, d_mm in zip(b2, df["D_all_mm"]):
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width() / 2, h + 0.04, f"{h:.2f}\n(D={d_mm:.0f}mm)",
                 ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#0f766e")

    ax2.set_xticks(x)
    ax2.set_xticklabels(df["short"], fontsize=9.2, fontweight="bold", color="#0f172a")
    ax2.set_ylim(0.0, 2.85)
    ax2.set_ylabel("모듈러스 M = V / A (cm)", fontsize=10.2, fontweight="bold", color="#0f172a")
    ax2.set_title("부품별 모듈러스 비교 및 라이저 직경 (H = D, 전 표면 냉각)", fontsize=11.0, fontweight="bold", pad=12, color="#0f172a")
    ax2.grid(True, axis="y", linestyle=":", color="#cbd5e1", alpha=0.85)
    ax2.legend(loc="upper left", fontsize=8.4, frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    fig.suptitle(
        "4주차 실습 01: Chvorinov 법칙 기반 주물 응고시간 및 원통형 라이저 치수 설계 (C = 1.5 min/cm², n = 2, SF = 1.2)",
        fontsize=12.4, fontweight="bold", color="#0f172a", y=0.95
    )
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\n[저장 완료] {OUT_PNG}")


if __name__ == "__main__":
    main()
