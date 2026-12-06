from pydantic import BaseModel, Field


class Upgrade(BaseModel):
    """Улучшение с проверкой входных данных (pydantic)."""

    name: str = Field(min_length=1)
    base_cost: float = Field(gt=0)
    growth: float = Field(gt=1, description="Множитель роста цены за уровень")
    base_income: float = Field(ge=0, description="Прирост дохода в секунду за уровень")
