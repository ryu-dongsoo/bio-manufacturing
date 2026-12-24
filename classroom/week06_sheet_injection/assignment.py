# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 06 — 판금 굽힘·스프링백 및 사출성형 형체력 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week06.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""

import math


def bend_allowance(angle_deg: float, radius_mm: float, thickness_mm: float, k_factor: float = 0.44) -> float:
    """굽힘 여유 BA = (pi * angle_deg / 180) * (R + K * t) 반환 (mm)."""
    # TODO: 예외 검증(thickness_mm <= 0, radius_mm < 0, angle_deg <= 0) 및 BA 계산 구현
    raise NotImplementedError("TODO: implement bend_allowance")


def flat_pattern_length(leg1_mm: float, leg2_mm: float, thickness_mm: float, radius_mm: float, k_factor: float = 0.44) -> float:
    """90도 판금 굽힘 전개길이 L = (leg1 - (R+t)) + (leg2 - (R+t)) + BA 반환 (mm)."""
    # TODO: bend_allowance 를 활용한 90도 전개길이 계산 구현
    raise NotImplementedError("TODO: implement flat_pattern_length")


def clamping_force_ton(projected_area_cm2: float, cavity_pressure_mpa: float, safety_factor: float = 1.15) -> float:
    """사출성형 형체력(tonf) = (A_cm2 * P_MPa * 100 / 9806.65) * safety_factor 반환."""
    # TODO: 단위 환산 및 안전계수 반영 형체력(tonf) 계산 구현 (1 MPa * 1 cm^2 = 100 N)
    raise NotImplementedError("TODO: implement clamping_force_ton")
