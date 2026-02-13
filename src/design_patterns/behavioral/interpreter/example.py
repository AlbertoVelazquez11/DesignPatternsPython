# src/design_patterns/behavioral/interpreter/example.py
from __future__ import annotations

from design_patterns.behavioral.interpreter.pattern import Add, Number, Subtract


def run() -> None:
    # (10 + 4) - 3
    expr = Subtract(Add(Number(10), Number(4)), Number(3))
    print('Result:', expr.interpret())


if __name__ == '__main__':
    run()
