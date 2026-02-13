# src/design_patterns/behavioral/visitor/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ShapeVisitor(Protocol):
    def visit_circle(self, element: Circle) -> str: ...
    def visit_rectangle(self, element: Rectangle) -> str: ...


class Shape(Protocol):
    def accept(self, visitor: ShapeVisitor) -> str: ...


@dataclass(frozen=True)
class Circle:
    radius: float

    def accept(self, visitor: ShapeVisitor) -> str:
        return visitor.visit_circle(self)


@dataclass(frozen=True)
class Rectangle:
    width: float
    height: float

    def accept(self, visitor: ShapeVisitor) -> str:
        return visitor.visit_rectangle(self)


@dataclass(frozen=True)
class AreaVisitor:
    def visit_circle(self, element: Circle) -> str:
        area = 3.1416 * element.radius * element.radius
        return f'circle area={area:.2f}'

    def visit_rectangle(self, element: Rectangle) -> str:
        area = element.width * element.height
        return f'rectangle area={area:.2f}'
