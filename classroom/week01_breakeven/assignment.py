# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 01 — 제조공정 손익분기점 계산 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 터미널에서 `pytest tests/test_week01.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""


def unit_cost(fixed_cost: float, var_cost: float, qty: int) -> float:
    """생산량 qty에 대한 단위 원가 C(Q) = F / Q + v 반환 (qty <= 0 이면 ValueError)."""
    # TODO: qty <= 0 예외 처리 및 단위 원가 계산 구현
    raise NotImplementedError("TODO: implement unit_cost")


def breakeven_qty(f1: float, v1: float, f2: float, v2: float) -> float:
    """두 공정(1: 저고정비/고변동비, 2: 고고정비/저변동비)의 손익분기 수량 Q_BE 반환.
    공식: Q_BE = (f2 - f1) / (v1 - v2)
    v1 == v2 인 경우 ValueError 발생.
    """
    # TODO: 손익분기 수량 계산 구현
    raise NotImplementedError("TODO: implement breakeven_qty")


def best_process(qty: int, params: dict[str, tuple[float, float]]) -> str:
    """주어진 생산량 qty에서 단위 원가가 가장 낮은 공정 키 반환.
    예: params = {"AM": (50000, 12000), "CNC": (600000, 4500), "MOLD": (12000000, 800)}
    """
    # TODO: 최소 단위 원가 공정 키 반환 구현
    raise NotImplementedError("TODO: implement best_process")


if __name__ == "__main__":
    sample_params = {
        "AM": (50_000, 12_000),
        "CNC": (600_000, 4_500),
        "MOLD": (12_000_000, 800),
    }
    print("Q_BE (AM vs CNC):", round(breakeven_qty(*sample_params["AM"], *sample_params["CNC"]), 1))
    print("Q_BE (CNC vs MOLD):", round(breakeven_qty(*sample_params["CNC"], *sample_params["MOLD"]), 1))
    for q in (10, 200, 5_000, 10_000):
        print(f"Q={q:>6}: best={best_process(q, sample_params)}")
