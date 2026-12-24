# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assignment import bend_allowance, clamping_force_ton, flat_pattern_length  # noqa: E402


def test_bend_allowance_90():
    # pi/2 * (3.0 + 0.44 * 2.0) = 6.0947 mm
    assert bend_allowance(90.0, 3.0, 2.0, 0.44) == pytest.approx(6.0947, rel=1e-3)


def test_flat_pattern_length():
    # (50 - 5) + (40 - 5) + 6.0947 = 86.0947 mm
    assert flat_pattern_length(50.0, 40.0, 2.0, 3.0, 0.44) == pytest.approx(86.0947, rel=1e-3)


def test_clamping_force_ton():
    # 120 cm^2 * 40 MPa * 100 / 9806.65 * 1.15 = 56.288 tonf
    assert clamping_force_ton(120.0, 40.0, 1.15) == pytest.approx(56.288, rel=1e-3)
    with pytest.raises(ValueError):
        clamping_force_ton(0.0, 40.0)
