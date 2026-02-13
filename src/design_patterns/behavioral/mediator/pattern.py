# src/design_patterns/behavioral/mediator/pattern.py
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


class Mediator(Protocol):
    def send(self, sender: str, message: str) -> list[str]: ...


@dataclass
class ChatRoomMediator:
    users: list[str] = field(default_factory=list)

    def register(self, user: str) -> None:
        self.users.append(user)

    def send(self, sender: str, message: str) -> list[str]:
        return [f"to={u}: {sender}> {message}" for u in self.users if u != sender]


@dataclass(frozen=True)
class User:
    name: str
    mediator: ChatRoomMediator

    def send(self, message: str) -> list[str]:
        return self.mediator.send(self.name, message)
