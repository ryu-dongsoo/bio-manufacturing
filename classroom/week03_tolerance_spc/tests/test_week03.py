# -*- coding: utf-8 -*-
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from assignment import process_capability, rss_band, worst_case_band  # noqa: E402


def test_worst_case_band():
    assert worst_case_band([0.05, 0.03, 0.02]) == pytest.approx(0.10)
    assert worst_case_band([-0.04, 0.04]) == pytest.approx(0.08)


def test_rss_band():
    assert rss_band([0.03, 0.04]) == pytest.approx(0.05)


def test_process_capability_values():
    cp, cpk = process_capability(mean=49.98497, std=0.00161, lsl=49.975, usl=49.991)
    assert cp == pytest.approx(1.6563, rel=1e-3)
    assert cpk == pytest.approx(1.2484, rel=1e-3)


def test_process_capability_invalid_inputs():
    with pytest.raises(ValueError):
        process_capability(10.0, 0.0, 9.0, 11.0)
    with pytest.raises(ValueError):
        process_capability(10.0, 0.1, 11.0, 10.0)
