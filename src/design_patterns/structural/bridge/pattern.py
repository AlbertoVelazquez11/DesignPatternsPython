# src/design_patterns/structural/bridge/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# Implementor
class Device(Protocol):
    def is_enabled(self) -> bool: ...
    def enable(self) -> None: ...
    def disable(self) -> None: ...
    def get_volume(self) -> int: ...
    def set_volume(self, value: int) -> None: ...


# Concrete Implementors
@dataclass
class TV:
    _enabled: bool = False
    _volume: int = 30

    def is_enabled(self) -> bool:
        return self._enabled

    def enable(self) -> None:
        self._enabled = True

    def disable(self) -> None:
        self._enabled = False

    def get_volume(self) -> int:
        return self._volume

    def set_volume(self, value: int) -> None:
        self._volume = max(0, min(100, value))


@dataclass
class Radio:
    _enabled: bool = False
    _volume: int = 50

    def is_enabled(self) -> bool:
        return self._enabled

    def enable(self) -> None:
        self._enabled = True

    def disable(self) -> None:
        self._enabled = False

    def get_volume(self) -> int:
        return self._volume

    def set_volume(self, value: int) -> None:
        self._volume = max(0, min(100, value))


# Abstraction
@dataclass
class RemoteControl:
    device: Device

    def toggle_power(self) -> None:
        if self.device.is_enabled():
            self.device.disable()
            return
        self.device.enable()

    def volume_up(self) -> None:
        self.device.set_volume(self.device.get_volume() + 10)

    def volume_down(self) -> None:
        self.device.set_volume(self.device.get_volume() - 10)


# Refined Abstraction
@dataclass
class AdvancedRemoteControl(RemoteControl):
    def mute(self) -> None:
        self.device.set_volume(0)
