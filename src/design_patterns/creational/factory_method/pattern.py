# src/design_patterns/creational/factory_method/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# Product
class Notifier(Protocol):
    def send(self, to: str, message: str) -> None:
        """Envía un mensaje a un destinatario."""


@dataclass(frozen=True)
class EmailNotifier:
    def send(self, to: str, message: str) -> None:
        print(f"[EMAIL] to={to} msg={message}")


@dataclass(frozen=True)
class SMSNotifier:
    def send(self, to: str, message: str) -> None:
        print(f"[SMS] to={to} msg={message}")


# Creator
class NotificationService(Protocol):
    def create_notifier(self) -> Notifier:
        """Factory Method: crea el producto."""

    def notify(self, to: str, message: str) -> None:
        """Lógica de negocio que usa el producto creado por la fábrica."""
        notifier = self.create_notifier()
        notifier.send(to, message)


@dataclass(frozen=True)
class EmailNotificationService:
    def create_notifier(self) -> Notifier:
        return EmailNotifier()

    def notify(self, to: str, message: str) -> None:
        notifier = self.create_notifier()
        notifier.send(to, message)


@dataclass(frozen=True)
class SMSNotificationService:
    def create_notifier(self) -> Notifier:
        return SMSNotifier()

    def notify(self, to: str, message: str) -> None:
        notifier = self.create_notifier()
        notifier.send(to, message)


def service_from_channel(channel: str) -> NotificationService:
    """
    Fábrica simple para seleccionar el Creator adecuado.
    (No es el patrón en sí; es un helper para la demo.)
    """
    normalized = channel.strip().lower()
    if normalized in {"email", "mail"}:
        return EmailNotificationService()
    if normalized in {"sms", "text"}:
        return SMSNotificationService()
    raise ValueError(f"Canal no soportado: {channel!r}")
