# src/design_patterns/behavioral/command/example.py
from __future__ import annotations

from design_patterns.behavioral.command.pattern import Light, RemoteControl, TurnOffCommand, TurnOnCommand


def run() -> None:
    light = Light()
    remote = RemoteControl()

    print(remote.submit(TurnOnCommand(light)))
    print(remote.submit(TurnOffCommand(light)))
    print('History:', remote.history)


if __name__ == '__main__':
    run()
