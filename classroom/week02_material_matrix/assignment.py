# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 02 — 재료 선정 가중합 매트릭스 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 터미널에서 `pytest tests/test_week02.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""


def validate_weights(weights: list[float], tol: float = 1e-6) -> None:
    """가중치 합이 1.0 인지 확인하고, 음수 또는 합 불일치 시 ValueError 발생."""
    # TODO: 음수 가중치 및 총합 검증 구현
    raise NotImplementedError("TODO: implement validate_weights")


def invert_cost_or_density(raw_score_1_to_5: int) -> int:
    """원가/밀도 등 낮을수록 우수한 지표의 1~5점 반전 (6 - raw_score)."""
    # TODO: 범위(1~5) 검증 및 반전 점수 반환 구현
    raise NotImplementedError("TODO: implement invert_cost_or_density")


def rank_materials(
    score_table: dict[str, list[float]], weights: list[float]
) -> list[tuple[str, float]]:
    """후보 소재별 가중합 총점을 계산해 내림차순 [(소재명, 총점), ...] 반환."""
    # TODO: validate_weights 호출 후 가중합 내림차순 정렬 구현
    raise NotImplementedError("TODO: implement rank_materials")
