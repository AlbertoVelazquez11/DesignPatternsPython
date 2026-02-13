# src/design_patterns/behavioral/command/pattern.py
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


class Command(Protocol):
    def execute(self) -> str: ...


@dataclass
class Light:
    is_on: bool = False

    def turn_on(self) -> str:
        self.is_on = True
        return 'light on'

    def turn_off(self) -> str:
        self.is_on = False
        return 'light off'


@dataclass(frozen=True)
class TurnOnCommand:
    light: Light

    def execute(self) -> str:
        return self.light.turn_on()


@dataclass(frozen=True)
class TurnOffCommand:
    light: Light

    def execute(self) -> str:
        return self.light.turn_off()


@dataclass
class RemoteControl:
    history: list[str] = field(default_factory=list)

    def submit(self, command: Command) -> str:
        result = command.execute()
        self.history.append(result)
        return result
