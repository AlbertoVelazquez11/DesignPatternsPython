# src/design_patterns/behavioral/mediator/example.py
from __future__ import annotations

from design_patterns.behavioral.mediator.pattern import ChatRoomMediator, User


def run() -> None:
    mediator = ChatRoomMediator()
    mediator.register('Ana')
    mediator.register('Luis')
    mediator.register('Mia')

    ana = User('Ana', mediator)
    for line in ana.send('Hola equipo'):
        print(line)


if __name__ == '__main__':
    run()
