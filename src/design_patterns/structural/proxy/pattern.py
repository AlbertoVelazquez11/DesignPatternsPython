# src/design_patterns/structural/proxy/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# Subject
class Image(Protocol):
    def display(self) -> str: ...


# Real Subject
@dataclass(frozen=True)
class RealImage:
    path: str

    def display(self) -> str:
        return f'display:{self.path}'


# Proxy
@dataclass
class CachedImageProxy:
    path: str
    _real: RealImage | None = None

    def display(self) -> str:
        if self._real is None:
            self._real = RealImage(self.path)
            return f'load:{self.path} -> {self._real.display()}'
        return self._real.display()
