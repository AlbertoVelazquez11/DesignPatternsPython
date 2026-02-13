# src/design_patterns/structural/bridge/example.py
from __future__ import annotations

from design_patterns.structural.bridge.pattern import AdvancedRemoteControl, TV


def run() -> None:
    tv = TV()
    remote = AdvancedRemoteControl(device=tv)

    remote.toggle_power()
    remote.volume_up()
    remote.volume_up()

    print('TV on:', tv.is_enabled())
    print('Volume:', tv.get_volume())

    remote.mute()
    print('Muted volume:', tv.get_volume())


if __name__ == '__main__':
    run()
