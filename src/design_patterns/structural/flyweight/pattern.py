# src/design_patterns/structural/flyweight/pattern.py
from __future__ import annotations

from dataclasses import dataclass


# Flyweight
@dataclass(frozen=True)
class TextStyle:
    font_family: str
    font_size: int
    bold: bool

    def render(self, char: str, position: int) -> str:
        weight = 'bold' if self.bold else 'normal'
        return f"[{position}] '{char}' {self.font_family} {self.font_size}px {weight}"


# Flyweight Factory
@dataclass
class TextStyleFactory:
    _cache: dict[tuple[str, int, bool], TextStyle]

    def __init__(self) -> None:
        self._cache = {}

    def get_style(self, font_family: str, font_size: int, bold: bool) -> TextStyle:
        key = (font_family, font_size, bold)
        if key not in self._cache:
            self._cache[key] = TextStyle(*key)
        return self._cache[key]

    def count(self) -> int:
        return len(self._cache)


# Context
@dataclass(frozen=True)
class Glyph:
    char: str
    position: int
    style: TextStyle

    def render(self) -> str:
        return self.style.render(self.char, self.position)
