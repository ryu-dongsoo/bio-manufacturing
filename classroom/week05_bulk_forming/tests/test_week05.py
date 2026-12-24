# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assignment import (  # noqa: E402
    extrusion_pressure_mpa,
    max_rolling_draft,
    slab_forging_factor,
    true_strain,
)


def test_true_strain():
    assert true_strain(100.0, 50.0) == pytest.approx(0.693147, rel=1e-4)
    with pytest.raises(ValueError):
        true_strain(100.0, 0.0)


def test_slab_forging_factor():
    # mu=0.12, D=75.4, h=50 -> 1 + 0.12*75.4/150 = 1.06032
    assert slab_forging_factor(0.12, 75.4, 50.0) == pytest.approx(1.06032, rel=1e-3)


def test_max_rolling_draft():
    assert max_rolling_draft(0.10, 250.0) == pytest.approx(2.50)


def test_extrusion_pressure_mpa():
    assert extrusion_pressure_mpa(175.0, 16.0) == pytest.approx(485.203, rel=1e-3)
    with pytest.raises(ValueError):
        extrusion_pressure_mpa(175.0, 1.0)
