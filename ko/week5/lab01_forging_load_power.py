# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 유동수 (Dongsoo Ryu). All rights reserved.
#   - 소속 (Affiliation) : 전북대학교 생물산업기계공학과
#   - 성명 (Author)      : 유동수 (Dongsoo Ryu)
#   - 이메일 (Contact)   : ryudongsoo@jbnu.ac.kr
#   - 교과목 (Course)    : 생물산업기계공작법 (Bioindustrial Mechanical Technology)
# =============================================================================

"""
5주차 실습 01: SM45C 기어 블랭크 냉간/열간 업세팅 단조 하중·동력 및 마찰 민감도 분석
- 기준 수식: Kalpakjian 제8판 자유단조 마찰언덕 하중식 F = Y_f * A * (1 + 2*mu*r / (3*h))
- 재료 물성: 교육용 표준 교과서 참고값 (AISI 1045 / SM45C 일반 범위)
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_PNG = Path(__file__).resolve().parent / "lab01_forging_load_power.png"


def main() -> None:
    # 1. 초기 빌릿 치수 및 목표 압하 조건 (SM45C 감속기 기어 블랭크)
    d0 = 0.080  # m (80 mm)
    h0 = 0.100  # m (100 mm)
    hf = 0.050  # m (50 mm, 높이 50% 압하)

    vol = (np.pi / 4.0) * d0**2 * h0
    af = vol / hf
    rf = np.sqrt(af / np.pi)
    df = 2.0 * rf
    eps_f = np.log(h0 / hf)

    # 2. 냉간(20°C) vs 열간(1100°C) 유동응력 모델 (교과서 참고값)
    # 냉간: Hollomon 식 sigma_f = K * eps^n
    k_cold = 1000.0  # MPa
    n_cold = 0.22
    mu_cold = 0.08

    # 열간: 변형률 속도 민감 모델 sigma_f = C * eps_dot^m (v = 0.10 m/s)
    c_hot = 120.0  # MPa*s^m
    m_hot = 0.14
    mu_hot = 0.25

    v_ram = 0.10  # m/s (프레스 램 속도)
    eta = 0.80    # 프레스 기계 효율

    # 최종 변형 시점의 순간 유동응력(피크 하중용) 및 평균 유동응력(일량 계산용)
    yf_cold = k_cold * (eps_f**n_cold)               # MPa
    yavg_cold = yf_cold / (n_cold + 1.0)             # MPa

    eps_dot_f = v_ram / hf                           # s^-1
    yf_hot = c_hot * (eps_dot_f**m_hot)              # MPa

    # 마찰언덕 계수 Q = 1 + 2*mu*r / (3*h)
    q_cold = 1.0 + (2.0 * mu_cold * rf) / (3.0 * hf)
    q_hot = 1.0 + (2.0 * mu_hot * rf) / (3.0 * hf)

    # 피크 단조 하중 (MN) 및 소요 동력 (kW)
    f0_cold_mn = (yf_cold * 1e6 * af) / 1e6          # 무마찰 기준 (MN)
    f_cold_mn = f0_cold_mn * q_cold
    f0_hot_mn = (yf_hot * 1e6 * af) / 1e6            # 무마찰 기준 (MN)
    f_hot_mn = f0_hot_mn * q_hot

    p_cold_kw = (f_cold_mn * 1e6 * v_ram) / (eta * 1000.0)
    p_hot_kw = (f_hot_mn * 1e6 * v_ram) / (eta * 1000.0)

    # 3. 행정 진행에 따른 하중 이력 (h: 99 mm -> 50 mm, 0.5% ~ 50% 압하)
    h_arr = np.linspace(h0 * 0.995, hf, 200)
    red_pct = (1.0 - h_arr / h0) * 100.0
    eps_arr = np.log(h0 / h_arr)
    a_arr = vol / h_arr
    r_arr = np.sqrt(a_arr / np.pi)

    yf_cold_arr = k_cold * (eps_arr**n_cold)
    f_cold_stroke = (yf_cold_arr * a_arr) * (1.0 + (2.0 * mu_cold * r_arr) / (3.0 * h_arr))

    edot_arr = v_ram / h_arr
    yf_hot_arr = c_hot * (edot_arr**m_hot)
    f_hot_stroke = (yf_hot_arr * a_arr) * (1.0 + (2.0 * mu_hot * r_arr) / (3.0 * h_arr))

    # 수치 적분 변형 에너지 (kJ, -dh 방향 적분)
    w_ideal_cold_kj = (vol * yavg_cold * 1e6 * eps_f) / 1000.0
    w_cold_kj = np.abs(np.trapezoid(f_cold_stroke * 1e6, h_arr)) / 1000.0 if hasattr(np, "trapezoid") else np.abs(np.trapz(f_cold_stroke * 1e6, h_arr)) / 1000.0
    w_hot_kj = np.abs(np.trapezoid(f_hot_stroke * 1e6, h_arr)) / 1000.0 if hasattr(np, "trapezoid") else np.abs(np.trapz(f_hot_stroke * 1e6, h_arr)) / 1000.0

    # 검증 출력
    print("=== Week 05 Lab 01: SM45C Gear Blank Upsetting ===")
    print(f"Initial: d0={d0*1000:.1f} mm, h0={h0*1000:.1f} mm, V={vol*1e6:.2f} cm^3")
    print(f"Final  : df={df*1000:.2f} mm, rf={rf*1000:.2f} mm, hf={hf*1000:.1f} mm, Af={af*1e6:.2f} mm^2")
    print(f"True strain (final) eps_f = {eps_f:.4f}")
    print(f"[Cold 20C]  K={k_cold:.0f} MPa, n={n_cold:.2f}, mu={mu_cold:.2f}")
    print(f"  Y_f(eps_f)={yf_cold:.2f} MPa, Y_avg={yavg_cold:.2f} MPa, Q={q_cold:.4f}")
    print(f"  F0={f0_cold_mn:.3f} MN, F_peak={f_cold_mn:.3f} MN ({f_cold_mn*1000/9.80665:.1f} tonf)")
    print(f"  Power (v={v_ram:.2f} m/s, eta={eta:.2f}) = {p_cold_kw:.1f} kW")
    print(f"  Ideal work={w_ideal_cold_kj:.2f} kJ, Actual stroke work(with friction)={w_cold_kj:.2f} kJ")
    print(f"[Hot 1100C] C={c_hot:.0f} MPa*s^m, m={m_hot:.2f}, mu={mu_hot:.2f}, eps_dot_f={eps_dot_f:.2f} s^-1")
    print(f"  Y_f(eps_dot_f)={yf_hot:.2f} MPa, Q={q_hot:.4f}")
    print(f"  F0={f0_hot_mn:.3f} MN, F_peak={f_hot_mn:.3f} MN ({f_hot_mn*1000/9.80665:.1f} tonf)")
    print(f"  Power (v={v_ram:.2f} m/s, eta={eta:.2f}) = {p_hot_kw:.1f} kW")
    print(f"  Stroke work(with friction)={w_hot_kj:.2f} kJ")
    print(f"Load ratio (Cold / Hot) = {f_cold_mn / f_hot_mn:.2f}x")

    # 4. 마찰계수 민감도 곡선 (0.00 ~ 0.50)
    mu_arr = np.linspace(0.0, 0.50, 150)
    f_cold_mu = f0_cold_mn * (1.0 + (2.0 * mu_arr * rf) / (3.0 * hf))
    f_hot_mu = f0_hot_mn * (1.0 + (2.0 * mu_arr * rf) / (3.0 * hf))

    # 5. 그래프 생성 (순수 흰색 배경 #FFFFFF, 2분할)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.2), facecolor="#FFFFFF")
    for ax in (ax1, ax2):
        ax.set_facecolor("#FFFFFF")
        ax.grid(True, color="#e2e8f0", lw=0.8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    # 좌측: 마찰계수 mu 민감도
    ax1.plot(mu_arr, f_cold_mu, color="#0052A5", lw=2.6, label="냉간 업세팅 (20°C)")
    ax1.plot(mu_arr, f_hot_mu, color="#dc2626", lw=2.6, ls="--", label="열간 업세팅 (1100°C)")
    ax1.scatter([mu_cold], [f_cold_mn], color="#0052A5", s=65, zorder=5)
    ax1.scatter([mu_hot], [f_hot_mn], color="#dc2626", s=65, zorder=5)

    ax1.annotate(
        f"냉간 기준 (μ={mu_cold:.2f})\n{f_cold_mn:.2f} MN",
        xy=(mu_cold, f_cold_mn),
        xytext=(0.14, f_cold_mn + 1.55),
        fontsize=8.8,
        fontweight="bold",
        color="#0052A5",
        arrowprops=dict(arrowstyle="->", color="#0052A5", lw=1.2),
    )
    ax1.annotate(
        f"열간 기준 (μ={mu_hot:.2f})\n{f_hot_mn:.2f} MN",
        xy=(mu_hot, f_hot_mn),
        xytext=(0.27, f_hot_mn + 1.65),
        fontsize=8.8,
        fontweight="bold",
        color="#dc2626",
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.2),
    )

    ax1.set_title("마찰계수(μ)에 따른 피크 단조 하중 민감도", fontsize=11.8, fontweight="bold", color="#0f172a", pad=10)
    ax1.set_xlabel("마찰계수 Friction Coefficient (μ)", fontsize=10.2, fontweight="bold")
    ax1.set_ylabel("피크 단조 하중 Peak Load (MN)", fontsize=10.2, fontweight="bold")
    ax1.set_xlim(0.0, 0.50)
    ax1.set_ylim(0.0, 14.5)
    ax1.legend(loc="upper left", frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=9.2)

    # 우측: 행정 압하율(%)에 따른 하중 변화
    ax2.plot(red_pct, f_cold_stroke, color="#0052A5", lw=2.6, label=f"냉간 (μ={mu_cold:.2f}, {w_cold_kj:.1f} kJ)")
    ax2.plot(red_pct, f_hot_stroke, color="#dc2626", lw=2.6, ls="--", label=f"열간 (μ={mu_hot:.2f}, {w_hot_kj:.1f} kJ)")
    ax2.scatter([50.0], [f_cold_mn], color="#0052A5", s=65, zorder=5)
    ax2.scatter([50.0], [f_hot_mn], color="#dc2626", s=65, zorder=5)

    ax2.annotate(
        f"최종 냉간\n{f_cold_mn:.2f} MN",
        xy=(50.0, f_cold_mn),
        xytext=(36.0, f_cold_mn + 1.35),
        fontsize=8.8,
        fontweight="bold",
        color="#0052A5",
        arrowprops=dict(arrowstyle="->", color="#0052A5", lw=1.2),
    )
    ax2.annotate(
        f"최종 열간\n{f_hot_mn:.2f} MN",
        xy=(50.0, f_hot_mn),
        xytext=(35.0, f_hot_mn + 1.85),
        fontsize=8.8,
        fontweight="bold",
        color="#dc2626",
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.2),
    )

    ax2.set_title("높이 압하율(%)에 따른 업세팅 하중 곡선", fontsize=11.8, fontweight="bold", color="#0f172a", pad=10)
    ax2.set_xlabel("높이 압하율 Height Reduction (%)", fontsize=10.2, fontweight="bold")
    ax2.set_ylabel("성형 하중 Forging Load (MN)", fontsize=10.2, fontweight="bold")
    ax2.set_xlim(0.0, 54.0)
    ax2.set_ylim(0.0, 12.5)
    ax2.legend(loc="upper left", frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1", fontsize=9.2)

    fig.suptitle(
        "SM45C 기어 블랭크 자유단조(업세팅) 하중 해석 — Ø80×100 mm → h=50 mm (교과서 참고값)",
        fontsize=12.8,
        fontweight="bold",
        color="#0f172a",
        y=0.98,
    )
    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.93))
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
