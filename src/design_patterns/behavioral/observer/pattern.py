# src/design_patterns/behavioral/observer/pattern.py
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


class Observer(Protocol):
    def update(self, news: str) -> str: ...


@dataclass(frozen=True)
class EmailSubscriber:
    email: str

    def update(self, news: str) -> str:
        return f"email->{self.email}: {news}"


@dataclass(frozen=True)
class SMSSubscriber:
    phone: str

    def update(self, news: str) -> str:
        return f"sms->{self.phone}: {news}"


@dataclass
class NewsPublisher:
    _subs: list[Observer] = field(default_factory=list)

    def subscribe(self, observer: Observer) -> None:
        self._subs.append(observer)

    def unsubscribe(self, observer: Observer) -> None:
        self._subs = [o for o in self._subs if o is not observer]

    def publish(self, news: str) -> list[str]:
        return [obs.update(news) for obs in self._subs]
