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
7주차 실습 02: DfAM 6항목 설계 검토표 및 적층(FDM·SLS) vs CNC 손익분기 비교
대상 부품: 농기계 방제 노즐 매니폴드 · 경량 센서 브래킷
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
OUT_PNG = HERE / "lab02_dfam_design_audit.png"


def evaluate_dfam() -> pd.DataFrame:
    items = [
        # (항목명, 초기값, 개선값, 기준설명, 단위, 가중치, 판정함수설명)
        {"item": "최소 벽두께",        "before": 0.8,  "after": 2.0,  "rule": "≥ 1.2 mm",   "unit": "mm", "weight": 0.20, "pass_b": False, "pass_a": True, "score_b": 40, "score_a": 95},
        {"item": "오버행 각도(수직비)","before": 62.0, "after": 38.0, "rule": "≤ 45°",      "unit": "°",  "weight": 0.20, "pass_b": False, "pass_a": True, "score_b": 35, "score_a": 92},
        {"item": "수평 구멍 직경",     "before": 2.5,  "after": 5.0,  "rule": "≥ 4.0 mm",   "unit": "mm", "weight": 0.15, "pass_b": False, "pass_a": True, "score_b": 45, "score_a": 90},
        {"item": "핀·보스 종횡비(H/D)","before": 6.0,  "after": 3.0,  "rule": "≤ 4.0",      "unit": "-",  "weight": 0.15, "pass_b": False, "pass_a": True, "score_b": 50, "score_a": 88},
        {"item": "부품 통합 수",       "before": 6.0,  "after": 1.0,  "rule": "≤ 2 ea",     "unit": "ea", "weight": 0.15, "pass_b": False, "pass_a": True, "score_b": 30, "score_a": 100},
        {"item": "경량화율",           "before": 0.0,  "after": 38.5, "rule": "≥ 25.0%",    "unit": "%",  "weight": 0.15, "pass_b": False, "pass_a": True, "score_b": 20, "score_a": 96},
    ]
    return pd.DataFrame(items)


def breakeven_params() -> dict:
    # 교육용 가정 원가 (고정비 KRW, 변동비 KRW/ea)
    return {
        "FDM (PETG)":   {"fixed": 40_000.0,  "var": 14_200.0, "color": "#0D9488", "ls": "--"},
        "SLS (PA12)":   {"fixed": 240_000.0, "var": 9_200.0,  "color": "#0052A5", "ls": "-"},
        "CNC (Al6061)": {"fixed": 650_000.0, "var": 5_100.0,  "color": "#DC2626", "ls": "-."},
    }


def make_plot(df_audit: pd.DataFrame, proc: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.6), facecolor="#FFFFFF")
    fig.patch.set_facecolor("#FFFFFF")

    # 패널 A: DfAM 6항목 점수 비교 (수평 막대)
    y = np.arange(len(df_audit))
    h = 0.34
    labels = df_audit["item"].tolist()[::-1]
    sb = df_audit["score_b"].values[::-1]
    sa = df_audit["score_a"].values[::-1]

    b1 = ax1.barh(y - h / 2, sb, height=h, color="#94A3B8", label="초기 설계 (개선 전)")
    b2 = ax1.barh(y + h / 2, sa, height=h, color="#0052A5", label="DfAM 개선 설계")
    ax1.axvline(70, color="#DC2626", ls="--", lw=1.3, label="통과 기준 (70점)")

    for bar, val in zip(b1, sb):
        ax1.text(val + 1.8, bar.get_y() + bar.get_height() / 2, f"{val}", va="center", ha="left", fontsize=8.0, color="#334155", fontweight="bold")
    for bar, val in zip(b2, sa):
        ax1.text(val + 1.8, bar.get_y() + bar.get_height() / 2, f"{val}", va="center", ha="left", fontsize=8.0, color="#0052A5", fontweight="bold")

    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=9.8, fontweight="bold")
    ax1.set_xlim(0, 118)
    ax1.set_xlabel("DfAM 적합도 점수 (점)", fontsize=10.5, fontweight="bold")
    ax1.set_title("(a) DfAM 6항목 설계 검토 점수 비교", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax1.grid(axis="x", color="#E2E8F0", lw=0.7)
    ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.5, ncol=3)

    # 패널 B: 적층(FDM·SLS) vs CNC 손익분기 비교 (Q = 10 ~ 260)
    q = np.linspace(10, 260, 400)
    for name, p in proc.items():
        c_unit = (p["fixed"] / q + p["var"]) / 1000.0
        ax2.plot(q, c_unit, color=p["color"], ls=p["ls"], lw=2.3, label=name)

    q_fdm_sls = (proc["SLS (PA12)"]["fixed"] - proc["FDM (PETG)"]["fixed"]) / (proc["FDM (PETG)"]["var"] - proc["SLS (PA12)"]["var"])
    c_fdm_sls = (proc["FDM (PETG)"]["fixed"] / q_fdm_sls + proc["FDM (PETG)"]["var"]) / 1000.0

    q_sls_cnc = (proc["CNC (Al6061)"]["fixed"] - proc["SLS (PA12)"]["fixed"]) / (proc["SLS (PA12)"]["var"] - proc["CNC (Al6061)"]["var"])
    c_sls_cnc = (proc["SLS (PA12)"]["fixed"] / q_sls_cnc + proc["SLS (PA12)"]["var"]) / 1000.0

    q_fdm_cnc = (proc["CNC (Al6061)"]["fixed"] - proc["FDM (PETG)"]["fixed"]) / (proc["FDM (PETG)"]["var"] - proc["CNC (Al6061)"]["var"])
    c_fdm_cnc = (proc["FDM (PETG)"]["fixed"] / q_fdm_cnc + proc["FDM (PETG)"]["var"]) / 1000.0

    ax2.scatter([q_fdm_sls, q_fdm_cnc, q_sls_cnc], [c_fdm_sls, c_fdm_cnc, c_sls_cnc], color="#0F172A", s=55, zorder=5)

    ax2.annotate(
        f"FDM↔SLS: {q_fdm_sls:.0f}개\n({c_fdm_sls*1000:,.0f}원)",
        xy=(q_fdm_sls, c_fdm_sls),
        xytext=(q_fdm_sls + 14, c_fdm_sls + 6.5),
        fontsize=8.2, fontweight="bold", color="#0F172A",
        arrowprops=dict(arrowstyle="->", color="#0D9488", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.25", fc="#FFFFFF", ec="#CBD5E1"),
    )
    ax2.annotate(
        f"SLS↔CNC: {q_sls_cnc:.0f}개\n({c_sls_cnc*1000:,.0f}원)",
        xy=(q_sls_cnc, c_sls_cnc),
        xytext=(q_sls_cnc + 24, c_sls_cnc + 6.0),
        fontsize=8.2, fontweight="bold", color="#0F172A",
        arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.25", fc="#FFFFFF", ec="#CBD5E1"),
    )
    ax2.annotate(
        f"FDM↔CNC: {q_fdm_cnc:.1f}개",
        xy=(q_fdm_cnc, c_fdm_cnc),
        xytext=(q_fdm_cnc - 42, c_fdm_cnc - 5.2),
        fontsize=7.9, fontweight="bold", color="#334155",
        arrowprops=dict(arrowstyle="->", color="#64748B", lw=1.1),
        bbox=dict(boxstyle="round,pad=0.2", fc="#FFFFFF", ec="#CBD5E1"),
    )

    ax2.set_xlim(10, 260)
    ax2.set_ylim(5, 36)
    ax2.set_xlabel("생산 수량 Q (개)", fontsize=10.5, fontweight="bold")
    ax2.set_ylabel("단위 제작비 C(Q) (천 원 / 개)", fontsize=10.5, fontweight="bold")
    ax2.set_title("(b) 적층(FDM·SLS) vs CNC 공정 손익분기 비교", fontsize=11.5, fontweight="bold", color="#0F172A", pad=12)
    ax2.grid(True, color="#E2E8F0", lw=0.7)
    ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper right", frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1", fontsize=8.8)

    fig.suptitle("DfAM 6항목 설계 검토 및 적층·절삭 손익분기 분석 [교육용 가정 모델]", fontsize=13.2, fontweight="bold", color="#0F172A", y=0.98)
    fig.tight_layout(rect=[0, 0.05, 1, 0.93])
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)


def main() -> None:
    df_audit = evaluate_dfam()
    proc = breakeven_params()

    w_before = float((df_audit["score_b"] * df_audit["weight"]).sum())
    w_after = float((df_audit["score_a"] * df_audit["weight"]).sum())
    pass_b = int(df_audit["pass_b"].sum())
    pass_a = int(df_audit["pass_a"].sum())

    print("=== DfAM 6항목 설계 검토표 ===")
    print(df_audit[["item", "before", "after", "unit", "rule", "score_b", "score_a", "pass_a"]].to_string(index=False))
    print(f"\n초기 설계 통과: {pass_b}/6 ({pass_b/6*100:.1f}%) | 가중 종합점수: {w_before:.1f}점")
    print(f"개선 설계 통과: {pass_a}/6 ({pass_a/6*100:.1f}%) | 가중 종합점수: {w_after:.1f}점 (+{w_after - w_before:.1f}점)")

    q_fdm_sls = (proc["SLS (PA12)"]["fixed"] - proc["FDM (PETG)"]["fixed"]) / (proc["FDM (PETG)"]["var"] - proc["SLS (PA12)"]["var"])
    c_fdm_sls = proc["FDM (PETG)"]["fixed"] / q_fdm_sls + proc["FDM (PETG)"]["var"]

    q_sls_cnc = (proc["CNC (Al6061)"]["fixed"] - proc["SLS (PA12)"]["fixed"]) / (proc["SLS (PA12)"]["var"] - proc["CNC (Al6061)"]["var"])
    c_sls_cnc = proc["SLS (PA12)"]["fixed"] / q_sls_cnc + proc["SLS (PA12)"]["var"]

    q_fdm_cnc = (proc["CNC (Al6061)"]["fixed"] - proc["FDM (PETG)"]["fixed"]) / (proc["FDM (PETG)"]["var"] - proc["CNC (Al6061)"]["var"])
    c_fdm_cnc = proc["FDM (PETG)"]["fixed"] / q_fdm_cnc + proc["FDM (PETG)"]["var"]

    print("\n=== 적층(FDM·SLS) vs CNC 손익분기점 ===")
    print(f"Q_BE (FDM <-> SLS) : {q_fdm_sls:.1f} ea | 단가: {c_fdm_sls:,.0f} 원")
    print(f"Q_BE (FDM <-> CNC) : {q_fdm_cnc:.1f} ea | 단가: {c_fdm_cnc:,.0f} 원")
    print(f"Q_BE (SLS <-> CNC) : {q_sls_cnc:.1f} ea | 단가: {c_sls_cnc:,.0f} 원")

    print("\n=== 생산 수량별 최적 공정 ===")
    for qty in [10, 40, 75, 100, 200]:
        costs = {n: p["fixed"] / qty + p["var"] for n, p in proc.items()}
        best = min(costs, key=costs.get)
        print(f"Q = {qty:3d} ea → 최적: {best:12s} ({costs[best]:,.0f} 원/개)")

    make_plot(df_audit, proc)
    print(f"\nSaved: {OUT_PNG}")


if __name__ == "__main__":
    main()
