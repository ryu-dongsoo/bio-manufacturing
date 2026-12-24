# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assignment import casting_yield, chvorinov_time, cylinder_riser_diameter  # noqa: E402


def test_chvorinov_time():
    assert chvorinov_time(136.4, 100.0, 1.5, n=2.0) == pytest.approx(2.790744, rel=1e-3)


def test_chvorinov_invalid():
    with pytest.raises(ValueError):
        chvorinov_time(0.0, 100.0, 1.5)


def test_cylinder_riser_diameter():
    # M_c = 1.364 cm, k = 1.2 -> D = 6 * 1.2 * 1.364 = 9.8208 cm
    assert cylinder_riser_diameter(1.364, 1.2) == pytest.approx(9.8208, rel=1e-3)


def test_casting_yield():
    assert casting_yield(10.0, 16.0) == pytest.approx(62.5)
    with pytest.raises(ValueError):
        casting_yield(5.0, 0.0)
