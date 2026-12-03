"""公式库 CI 自检：验证口径与边界校验。"""
import pytest
from al_formulas import (
    CellInput,
    theoretical_aluminum_kg,
    current_efficiency,
    dc_power_consumption,
    material_unit_consumption,
)


def test_theoretical_yield_positive():
    assert theoretical_aluminum_kg(600, 8) > 0


def test_current_efficiency_range():
    inp = CellInput(600, 8, 1514, 4.05)
    eta = current_efficiency(inp)
    assert 80 <= eta <= 100


def test_dc_power_consumption_positive():
    w = dc_power_consumption(4.05, 94.0)
    assert 12000 < w < 14500


def test_unit_consumption():
    assert abs(material_unit_consumption(21.0, 1000) - 21.0) < 1e-6


def test_invalid_input_raises():
    with pytest.raises(ValueError):
        theoretical_aluminum_kg(0, 8)
    with pytest.raises(ValueError):
        dc_power_consumption(4.0, 0)
