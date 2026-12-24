# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assignment import am_unit_cost, dfam_audit_pass, pbf_energy_density  # noqa: E402


def test_pbf_energy_density():
    # 200 W / (800 * 0.10 * 0.03) = 83.333 J/mm^3
    assert pbf_energy_density(200.0, 800.0, 0.10, 0.03) == pytest.approx(83.3333, rel=1e-3)
    with pytest.raises(ValueError):
        pbf_energy_density(200.0, 0.0, 0.10, 0.03)


def test_am_unit_cost():
    assert am_unit_cost(650_000.0, 5_100.0, 200) == pytest.approx(8_350.0)
    with pytest.raises(ValueError):
        am_unit_cost(650_000.0, 5_100.0, 0)


def test_dfam_audit_pass():
    assert dfam_audit_pass(1.6, 50.0, 0.4, 3.0) is True
    assert dfam_audit_pass(0.8, 50.0, 0.4, 3.0) is False
    assert dfam_audit_pass(1.6, 30.0, 0.4, 3.0) is False
