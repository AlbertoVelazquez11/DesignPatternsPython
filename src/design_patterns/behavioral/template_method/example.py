# src/design_patterns/behavioral/template_method/example.py
from __future__ import annotations

from design_patterns.behavioral.template_method.pattern import DashExporter, UppercaseExporter


def run() -> None:
    raw = 'uno, dos, tres'
    print(UppercaseExporter().export(raw))
    print(DashExporter().export(raw))


if __name__ == '__main__':
    run()
