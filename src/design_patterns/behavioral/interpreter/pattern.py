# src/design_patterns/behavioral/interpreter/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class Expression(Protocol):
    def interpret(self) -> int: ...


@dataclass(frozen=True)
class Number:
    value: int

    def interpret(self) -> int:
        return self.value


@dataclass(frozen=True)
class Add:
    left: Expression
    right: Expression

    def interpret(self) -> int:
        return self.left.interpret() + self.right.interpret()


@dataclass(frozen=True)
class Subtract:
    left: Expression
    right: Expression

    def interpret(self) -> int:
        return self.left.interpret() - self.right.interpret()
