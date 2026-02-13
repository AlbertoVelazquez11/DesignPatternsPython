# src/design_patterns/behavioral/state/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class TrafficLightState(Protocol):
    def next(self) -> TrafficLightState: ...
    def label(self) -> str: ...


@dataclass(frozen=True)
class RedState:
    def next(self) -> TrafficLightState:
        return GreenState()

    def label(self) -> str:
        return 'RED'


@dataclass(frozen=True)
class GreenState:
    def next(self) -> TrafficLightState:
        return YellowState()

    def label(self) -> str:
        return 'GREEN'


@dataclass(frozen=True)
class YellowState:
    def next(self) -> TrafficLightState:
        return RedState()

    def label(self) -> str:
        return 'YELLOW'


@dataclass
class TrafficLight:
    state: TrafficLightState = RedState()

    def step(self) -> str:
        self.state = self.state.next()
        return self.state.label()

    def current(self) -> str:
        return self.state.label()
