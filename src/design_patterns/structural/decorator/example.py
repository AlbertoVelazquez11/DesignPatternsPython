# src/design_patterns/structural/decorator/example.py
from __future__ import annotations

from design_patterns.structural.decorator.pattern import (
    InMemoryDataSource,
    PrefixDecorator,
    TrimDecorator,
    UppercaseDecorator,
)


def run() -> None:
    source = InMemoryDataSource()

    # Decorar en cadena (orden importa)
    decorated = UppercaseDecorator(PrefixDecorator(TrimDecorator(source), prefix="[DATA] "))

    decorated.write("   hola mundo   ")
    print(decorated.read())  # => [DATA] HOLA MUNDO


if __name__ == "__main__":
    run()
