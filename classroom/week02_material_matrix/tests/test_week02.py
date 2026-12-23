# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assignment import (  # noqa: E402
    invert_cost_or_density,
    rank_materials,
    validate_weights,
)


def test_validate_weights_ok():
    validate_weights([0.30, 0.30, 0.05, 0.15, 0.20])


def test_validate_weights_fail_sum():
    with pytest.raises(ValueError):
        validate_weights([0.30, 0.30, 0.10, 0.15, 0.20])


def test_invert_cost_score():
    assert invert_cost_or_density(1) == 5
    assert invert_cost_or_density(5) == 1
    assert invert_cost_or_density(3) == 3


def test_rank_materials_tiller_blade():
    # [강도/인성, 내마모/내식, 경량성, 가공성, 원가점수]
    scores = {
        "SS275": [3, 2, 1, 4, 5],
        "SM45C_QT": [4, 3, 1, 3, 4],
        "SCM440_CARB": [5, 5, 1, 2, 2],
    }
    weights = [0.30, 0.30, 0.05, 0.15, 0.20]
    ranked = rank_materials(scores, weights)
    assert ranked[0][0] == "SCM440_CARB"
    assert ranked[0][1] == pytest.approx(3.75)
    assert ranked[1][0] == "SM45C_QT"
    assert ranked[1][1] == pytest.approx(3.40)
