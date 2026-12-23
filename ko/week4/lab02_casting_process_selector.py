# -*- coding: utf-8 -*-
# =============================================================================
# Copyright (c) 2027 유동수 (Dongsoo Ryu). All rights reserved.
#   - 소속 (Affiliation) : 전북대학교 생물산업기계공학과
#   - 성명 (Author)      : 유동수 (Dongsoo Ryu)
#   - 이메일 (Contact)   : ryudongsoo@jbnu.ac.kr
#   - 교과목 (Course)    : 생물산업기계공작법 (Bioindustrial Mechanical Technology)
# =============================================================================

"""
4주차 실습 02: 생산량·재질·살두께·공차 기준 주조 공법 선정 평가표 및 막대 차트
- 비교 공법 4종: 사형주조(생형), 금형주조(중력), 다이캐스팅(냉실), 정밀주조(로스트왁스)
- 대상 부품 3종: 트랙터 엔진블록, 관개 펌프 임펠러, 수확기 센서 브래킷
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Malgun Gothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

HERE = Path(__file__).resolve().parent
OUT_PNG = HERE / "lab02_casting_process_selector.png"

PROCESS_LABELS = ["사형주조\n(생형)", "금형주조\n(중력)", "다이캐스팅\n(냉실)", "정밀주조\n(로스트왁스)"]
PROCESS_KEYS = ["sand", "permanent", "die", "investment"]
PROCESS_COLORS = ["#0052A5", "#0d9488", "#f59e0b", "#6366f1"]

# 기준별 공법 평가표 (5점 만점, 0 = 재질/공정 불가)
# 항목: [생산량 적합성, 재질 호환성, 박육 성형성, 치수 공차·표면조도, 금형비·단가 경제성]
WEIGHTS = np.array([0.25, 0.25, 0.15, 0.20, 0.15])
CRITERIA = ["생산량 적합성", "재질 호환성", "박육 성형성", "공차·표면조도", "경제성"]

SCENARIOS = [
    {
        "name": "트랙터 엔진블록",
        "spec": "연 500개 · 회주철(GC250) · 살두께 5.0 mm · ±1.5 mm",
        "scores": {
            "sand":       np.array([5.0, 5.0, 3.0, 3.0, 5.0]),
            "permanent":  np.array([2.5, 2.0, 3.0, 3.5, 2.0]),  # 철계 금형 수명 제약
            "die":        None,                                  # 고융점 철계 주조 불가
            "investment": np.array([3.0, 4.5, 4.5, 4.5, 1.5]),
        },
        "note": {"die": "불가(철계 고융점)"},
    },
    {
        "name": "관개 펌프 임펠러",
        "spec": "연 3,000개 · 스테인리스강(STS304) · 살두께 2.5 mm · ±0.25 mm",
        "scores": {
            "sand":       np.array([3.5, 4.5, 2.0, 2.0, 4.0]),
            "permanent":  None,                                  # STS304 중력 금형 부적합
            "die":        None,                                  # 고융점 강재 다이캐스팅 불가
            "investment": np.array([4.6, 5.0, 4.8, 4.8, 3.2]),
        },
        "note": {"permanent": "불가(고융점 강재)", "die": "불가(고융점 강재)"},
    },
    {
        "name": "수확기 센서 브래킷",
        "spec": "연 50,000개 · 알루미늄(ADC12) · 살두께 1.8 mm · ±0.10 mm",
        "scores": {
            "sand":       np.array([1.5, 4.0, 1.5, 1.5, 2.0]),
            "permanent":  np.array([3.5, 4.5, 3.0, 3.5, 3.5]),
            "die":        np.array([5.0, 5.0, 5.0, 4.8, 4.8]),
            "investment": np.array([2.0, 4.5, 4.5, 4.5, 1.8]),
        },
        "note": {},
    },
]


def main() -> None:
    assert abs(WEIGHTS.sum() - 1.0) < 1e-9, "가중치 합이 1.0이어야 합니다"

    print("=" * 88)
    print("[4주차 실습 02: 주조 공법 선정 평가표] 가중치:",
          ", ".join(f"{c} {w:.2f}" for c, w in zip(CRITERIA, WEIGHTS)))
    print("=" * 88)

    total_table = np.zeros((len(SCENARIOS), len(PROCESS_KEYS)))
    for s_idx, sc in enumerate(SCENARIOS):
        print(f"\n▶ {sc['name']} ({sc['spec']})")
        best_key, best_score = None, -1.0
        for p_idx, pk in enumerate(PROCESS_KEYS):
            p_name = PROCESS_LABELS[p_idx].replace("\n", " ")
            arr = sc["scores"][pk]
            if arr is None:
                total_table[s_idx, p_idx] = 0.0
                print(f"  - {p_name:14s}: 제약 불가 ({sc['note'].get(pk, '재질/온도 제약')})")
            else:
                tot = float(arr @ WEIGHTS)
                total_table[s_idx, p_idx] = tot
                detail = ", ".join(f"{v:.1f}" for v in arr)
                print(f"  - {p_name:14s}: {tot:.2f}점  [항목: {detail}]")
                if tot > best_score:
                    best_score = tot
                    best_key = p_name
        print(f"  => 추천 공법: {best_key} ({best_score:.2f} / 5.00점)")

    # 2패널 시각화 (#FFFFFF 순백 배경)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 6.0), facecolor="#FFFFFF",
                                   gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.subplots_adjust(left=0.065, right=0.97, top=0.84, bottom=0.23, wspace=0.27)

    # 좌측 패널: 부품별 4대 주조 공법 가중 종합점수 막대 차트
    ax1.set_facecolor("#FFFFFF")
    x = np.arange(len(SCENARIOS))
    width = 0.19
    for p_idx, (pk, label, color) in enumerate(zip(PROCESS_KEYS, PROCESS_LABELS, PROCESS_COLORS)):
        vals = total_table[:, p_idx]
        offsets = x + (p_idx - 1.5) * width
        bars = ax1.bar(offsets, vals, width=width, color=color, label=label.replace("\n", " "), edgecolor="#FFFFFF")
        for s_idx, (b, v) in enumerate(zip(bars, vals)):
            if v == 0.0:
                ax1.text(b.get_x() + b.get_width() / 2, 0.12, "불가",
                         ha="center", va="bottom", fontsize=7.2, color="#94a3b8", fontweight="bold", rotation=90)
            else:
                ax1.text(b.get_x() + b.get_width() / 2, v + 0.06, f"{v:.2f}",
                         ha="center", va="bottom", fontsize=7.6, color="#0f172a", fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels([sc["name"] for sc in SCENARIOS], fontsize=9.6, fontweight="bold", color="#0f172a")
    ax1.set_ylim(0, 5.55)
    ax1.set_ylabel("가중 종합점수 (5.00 만점)", fontsize=10.2, fontweight="bold", color="#0f172a")
    ax1.set_title("부품별 주조 공법 가중 종합점수 비교", fontsize=11.4, fontweight="bold", pad=12, color="#0f172a")
    ax1.grid(True, axis="y", linestyle=":", color="#cbd5e1", alpha=0.85)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2, fontsize=8.2,
               frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    # 우측 패널: 1위 공법별 항목 기여도 누적 막대 차트
    ax2.set_facecolor("#FFFFFF")
    winner_keys = ["sand", "investment", "die"]
    winner_titles = ["엔진블록\n(사형주조)", "펌프 임펠러\n(정밀주조)", "센서 브래킷\n(다이캐스팅)"]
    crit_colors = ["#0052A5", "#0d9488", "#14b8a6", "#f59e0b", "#64748b"]
    y_pos = np.arange(len(winner_keys))
    left_acc = np.zeros(len(winner_keys))

    for c_idx, (c_name, w_val, cc) in enumerate(zip(CRITERIA, WEIGHTS, crit_colors)):
        contrib = np.array([SCENARIOS[i]["scores"][winner_keys[i]][c_idx] * w_val for i in range(3)])
        ax2.barh(y_pos, contrib, left=left_acc, height=0.52, color=cc, edgecolor="#FFFFFF",
                 label=f"{c_name} ({w_val*100:.0f}%)")
        for i, val in enumerate(contrib):
            if val >= 0.42:
                ax2.text(left_acc[i] + val / 2, y_pos[i], f"{val:.2f}",
                         ha="center", va="center", fontsize=7.6, color="#FFFFFF", fontweight="bold")
        left_acc += contrib

    for i, tot in enumerate(left_acc):
        ax2.text(tot + 0.08, y_pos[i], f"{tot:.2f}점",
                 ha="left", va="center", fontsize=8.7, fontweight="bold", color="#0f172a")

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(winner_titles, fontsize=9.2, fontweight="bold", color="#0f172a")
    ax2.invert_yaxis()
    ax2.set_xlim(0, 5.65)
    ax2.set_xlabel("가중 점수 기여도 (합계 / 5.00)", fontsize=10.0, fontweight="bold", color="#0f172a")
    ax2.set_title("부품별 최적 공법 항목 기여도", fontsize=11.4, fontweight="bold", pad=12, color="#0f172a")
    ax2.grid(True, axis="x", linestyle=":", color="#cbd5e1", alpha=0.85)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2, fontsize=7.8,
               frameon=True, facecolor="#f8fafc", edgecolor="#cbd5e1")

    fig.suptitle(
        "4주차 실습 02: 생산량·재질·살두께·공차 기준 주조 공법 선정 평가표",
        fontsize=12.6, fontweight="bold", color="#0f172a", y=0.95
    )
    fig.savefig(OUT_PNG, dpi=180, facecolor="#FFFFFF")
    plt.close(fig)
    print(f"\n[저장 완료] {OUT_PNG}")


if __name__ == "__main__":
    main()
