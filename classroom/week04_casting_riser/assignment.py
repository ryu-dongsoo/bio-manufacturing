# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 04 — Chvorinov 응고시간 및 라이저 설계 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week04.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""


def chvorinov_time(volume_cm3: float, area_cm2: float, mold_const_b: float, n: float = 2.0) -> float:
    """Chvorinov 법칙 t = B * (V / A)^n 반환 (volume_cm3 <= 0 또는 area_cm2 <= 0 시 ValueError)."""
    # TODO: 예외 검증 및 응고시간 계산 구현
    raise NotImplementedError("TODO: implement chvorinov_time")


def cylinder_riser_diameter(modulus_cm: float, safety_factor_k: float = 1.2) -> float:
    """H = D 원통 라이저(M_r = D / 6) 기준 목표 직경 D = 6 * k * M_c 반환."""
    # TODO: 예외 검증(modulus_cm <= 0, safety_factor_k <= 0) 및 라이저 직경 계산 구현
    raise NotImplementedError("TODO: implement cylinder_riser_diameter")


def casting_yield(part_mass_kg: float, total_poured_kg: float) -> float:
    """주조 회수율(%) = (part_mass_kg / total_poured_kg) * 100 반환."""
    # TODO: 예외 검증(total_poured_kg <= 0, part_mass_kg < 0) 및 회수율 계산 구현
    raise NotImplementedError("TODO: implement casting_yield")
