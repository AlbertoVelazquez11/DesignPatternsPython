# src/design_patterns/behavioral/template_method/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class ReportExporter(Protocol):
    def export(self, raw: str) -> str: ...


@dataclass(frozen=True)
class BaseExporter:
    def export(self, raw: str) -> str:
        parsed = self.parse(raw)
        transformed = self.transform(parsed)
        return self.save(transformed)

    def parse(self, raw: str) -> list[str]:
        return [part.strip() for part in raw.split(',') if part.strip()]

    def transform(self, items: list[str]) -> list[str]:
        return items

    def save(self, items: list[str]) -> str:
        return '\n'.join(items)


@dataclass(frozen=True)
class UppercaseExporter(BaseExporter):
    def transform(self, items: list[str]) -> list[str]:
        return [item.upper() for item in items]


@dataclass(frozen=True)
class DashExporter(BaseExporter):
    def save(self, items: list[str]) -> str:
        return ' - '.join(items)
