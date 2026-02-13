# src/design_patterns/behavioral/strategy/example.py
from __future__ import annotations

from design_patterns.behavioral.strategy.pattern import (
    FixedDiscount,
    NoDiscount,
    PercentageDiscount,
    ShoppingCart,
)


def run() -> None:
    cart = ShoppingCart(base_price=100.0, strategy=NoDiscount())
    print("Base:", cart.checkout())

    cart.set_strategy(PercentageDiscount(percent=0.15))
    print("15% off:", cart.checkout())

    cart.set_strategy(FixedDiscount(amount=30.0))
    print("-30:", cart.checkout())


if __name__ == "__main__":
    run()
