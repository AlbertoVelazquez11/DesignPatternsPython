# src/design_patterns/creational/abstract_factory/example.py
from __future__ import annotations

from design_patterns.creational.abstract_factory.pattern import factory_from_os, render_screen


def run() -> None:
    for os_name in ["windows", "mac"]:
        factory = factory_from_os(os_name)
        print(f"== {os_name.upper()} ==")
        for line in render_screen(factory):
            print(line)
        print()


if __name__ == "__main__":
    run()
