# src/design_patterns/behavioral/strategy/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class PricingStrategy(Protocol):
    def final_price(self, base_price: float) -> float:
        """Devuelve el precio final dado un precio base."""


@dataclass(frozen=True)
class NoDiscount:
    def final_price(self, base_price: float) -> float:
        return base_price


@dataclass(frozen=True)
class PercentageDiscount:
    percent: float  # 0.10 = 10%

    def final_price(self, base_price: float) -> float:
        if not (0.0 <= self.percent <= 1.0):
            raise ValueError("percent debe estar entre 0.0 y 1.0")
        return base_price * (1.0 - self.percent)


@dataclass(frozen=True)
class FixedDiscount:
    amount: float

    def final_price(self, base_price: float) -> float:
        return max(0.0, base_price - self.amount)


@dataclass
class ShoppingCart:
    base_price: float
    strategy: PricingStrategy

    def checkout(self) -> float:
        return self.strategy.final_price(self.base_price)

    def set_strategy(self, strategy: PricingStrategy) -> None:
        self.strategy = strategy
