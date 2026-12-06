from loguru import logger

from woodcalc.models import Upgrade


def upgrade_cost(base_cost: float, growth: float, level: int) -> float:
    """Стоимость покупки улучшения на заданном уровне: base * growth**level."""
    if level < 0:
        raise ValueError("level must be >= 0")
    cost = base_cost * growth**level
    logger.debug("cost(base={}, growth={}, level={}) = {}", base_cost, growth, level, cost)
    return cost


def total_income(income_per_sec: float, seconds: float) -> float:
    """Накопленный доход за промежуток времени."""
    if seconds < 0:
        raise ValueError("seconds must be >= 0")
    return income_per_sec * seconds


def payback_time(cost: float, income_gain: float) -> float:
    """Время окупаемости покупки в секундах."""
    if income_gain <= 0:
        raise ValueError("income_gain must be > 0")
    return cost / income_gain


def evaluate(upgrade: Upgrade, level: int) -> dict[str, float]:
    """Сводка по улучшению: цена следующего уровня и время окупаемости."""
    cost = upgrade_cost(upgrade.base_cost, upgrade.growth, level)
    payback = payback_time(cost, upgrade.base_income)
    logger.info("{}: level={} cost={:.2f} payback={:.1f}s", upgrade.name, level, cost, payback)
    return {"cost": cost, "payback_sec": payback}
