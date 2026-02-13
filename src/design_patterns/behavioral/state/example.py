# src/design_patterns/behavioral/state/example.py
from __future__ import annotations

from design_patterns.behavioral.state.pattern import TrafficLight


def run() -> None:
    light = TrafficLight()
    print('Start:', light.current())
    print('Step:', light.step())
    print('Step:', light.step())
    print('Step:', light.step())


if __name__ == '__main__':
    run()
