# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assignment import best_process, breakeven_qty, unit_cost  # noqa: E402

PARAMS = {
    "AM": (50_000, 12_000),
    "CNC": (600_000, 4_500),
    "MOLD": (12_000_000, 800),
}


def test_unit_cost_basic():
    assert unit_cost(600_000, 4_500, 100) == pytest.approx(10_500.0)


def test_unit_cost_invalid_qty():
    with pytest.raises(ValueError):
        unit_cost(50_000, 12_000, 0)


def test_breakeven_qty_values():
    q1 = breakeven_qty(*PARAMS["AM"], *PARAMS["CNC"])
    q2 = breakeven_qty(*PARAMS["CNC"], *PARAMS["MOLD"])
    assert q1 == pytest.approx(73.3333, rel=1e-3)
    assert q2 == pytest.approx(3081.081, rel=1e-3)


def test_best_process_regimes():
    assert best_process(10, PARAMS) == "AM"
    assert best_process(200, PARAMS) == "CNC"
    assert best_process(5_000, PARAMS) == "MOLD"
    assert best_process(10_000, PARAMS) == "MOLD"
