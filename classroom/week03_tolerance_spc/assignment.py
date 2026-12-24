# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 03 — 공차 누적 해석 및 공정능력(Cp/Cpk) 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week03.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""

import math


def worst_case_band(tolerances: list[float]) -> float:
    """양방향 대칭 공차 목록 [±t1, ±t2, ...] 의 최악조건 누적 반폭 T_WC = sum(|ti|) 반환."""
    # TODO: 최악조건(Worst-Case) 누적 공차 반폭 계산 구현
    raise NotImplementedError("TODO: implement worst_case_band")


def rss_band(tolerances: list[float]) -> float:
    """양방향 대칭 공차 목록의 제곱합제곱근 누적 반폭 T_RSS = sqrt(sum(ti^2)) 반환."""
    # TODO: 통계적(RSS) 누적 공차 반폭 계산 구현
    raise NotImplementedError("TODO: implement rss_band")


def process_capability(
    mean: float, std: float, lsl: float, usl: float
) -> tuple[float, float]:
    """공정능력지수 (Cp, Cpk) 반환.
    - std <= 0 또는 usl <= lsl 인 경우 ValueError 발생
    - Cp  = (usl - lsl) / (6 * std)
    - Cpk = min((usl - mean) / (3 * std), (mean - lsl) / (3 * std))
    """
    # TODO: 예외 검증 및 (Cp, Cpk) 반환 구현
    raise NotImplementedError("TODO: implement process_capability")
