# src/design_patterns/behavioral/visitor/example.py
from __future__ import annotations

from design_patterns.behavioral.visitor.pattern import AreaVisitor, Circle, Rectangle


def run() -> None:
    visitor = AreaVisitor()
    shapes = [Circle(3), Rectangle(4, 5)]

    for shape in shapes:
        print(shape.accept(visitor))


if __name__ == '__main__':
    run()
