import pytest
from pydantic import ValidationError

from woodcalc.calculator import evaluate, payback_time, total_income, upgrade_cost
from woodcalc.models import Upgrade


def test_upgrade_cost_level_zero_equals_base():
    assert upgrade_cost(10, 1.15, 0) == 10


def test_upgrade_cost_grows_geometrically():
    assert upgrade_cost(10, 2, 3) == 80


def test_upgrade_cost_negative_level_rejected():
    with pytest.raises(ValueError):
        upgrade_cost(10, 1.15, -1)


def test_total_income():
    assert total_income(2, 3) == 7


def test_payback_time():
    assert payback_time(100, 4) == 25


def test_payback_requires_positive_gain():
    with pytest.raises(ValueError):
        payback_time(100, 0)


def test_evaluate_summary():
    result = evaluate(Upgrade(name="Axe", base_cost=10, growth=2, base_income=1), level=3)
    assert result == {"cost": 80, "payback_sec": 80}


def test_model_validation():
    with pytest.raises(ValidationError):
        Upgrade(name="Axe", base_cost=-5, growth=2, base_income=1)
