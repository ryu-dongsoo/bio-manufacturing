# -*- coding: utf-8 -*-
"""
[GitHub Classroom Starter] Week 07 — 적층제조(PBF 에너지밀도·원가) 및 DfAM 점검 과제

지시사항:
- 아래 3개 함수의 TODO 부분을 완성하세요.
- 완료 후 `pytest tests/test_week07.py -q` 실행으로 자동 검증하세요.
- AI 도구를 활용한 경우 SUBMISSION_REPORT.md 하단에 도구명과 검증 내역을 반드시 표기하세요.
"""


def pbf_energy_density(power_w: float, speed_mms: float, hatch_mm: float, layer_mm: float) -> float:
    """체적 에너지밀도 E_v = P / (v * h * t) 반환 (J/mm^3, 분모 <= 0 시 ValueError)."""
    # TODO: 예외 검증 및 체적 에너지밀도 계산 구현
    raise NotImplementedError("TODO: implement pbf_energy_density")


def am_unit_cost(fixed_cost: float, var_cost: float, qty: int) -> float:
    """생산량 qty에서의 단위 원가 C(Q) = F / Q + v 반환 (qty <= 0 시 ValueError)."""
    # TODO: 예외 검증 및 단위 원가 계산 구현
    raise NotImplementedError("TODO: implement am_unit_cost")


def dfam_audit_pass(
    min_wall_mm: float,
    overhang_deg: float,
    clearance_mm: float,
    hole_diam_mm: float,
) -> bool:
    """간이 DfAM 4항목 기준 통과 여부 반환:
    - 벽 두께 >= 1.2 mm
    - 오버행 각도(수평 기준) >= 45.0 deg
    - 조립 틈새 >= 0.3 mm
    - 수직 구멍 직경 >= 2.0 mm
    """
    # TODO: 4항목 모두 충족 시 True, 하나라도 미달 시 False 반환
    raise NotImplementedError("TODO: implement dfam_audit_pass")
