# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 05 — 벌크 소성가공 하중 계산 과제

지시사항:
- 아래 4개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week05.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""

import math


def true_strain(h0: float, h1: float) -> float:
    """진변형률 ε = ln(h0 / h1) 반환 (h0 <= 0 또는 h1 <= 0 시 ValueError)."""
    # TODO: 진변형률 계산 구현
    raise NotImplementedError("TODO: implement true_strain")


def slab_forging_factor(mu: float, diameter: float, height: float) -> float:
    """슬랩법 원주 단조 마찰계수항 Q = 1 + (mu * diameter) / (3 * height) 반환."""
    # TODO: 예외 검증(height <= 0, mu < 0, diameter <= 0) 및 Q 계산 구현
    raise NotImplementedError("TODO: implement slab_forging_factor")


def max_rolling_draft(mu: float, roll_radius_mm: float) -> float:
    """단독 물림 조건 최대 압하량 Δh_max = mu^2 * R 반환 (mm)."""
    # TODO: 예외 검증(mu < 0, roll_radius_mm <= 0) 및 Δh_max 계산 구현
    raise NotImplementedError("TODO: implement max_rolling_draft")


def extrusion_pressure_mpa(extrusion_const_k: float, extrusion_ratio_r: float) -> float:
    """이상 압출 압력 p = k * ln(R) 반환 (MPa, R <= 1 시 ValueError)."""
    # TODO: 예외 검증 및 압출 압력 계산 구현
    raise NotImplementedError("TODO: implement extrusion_pressure_mpa")
