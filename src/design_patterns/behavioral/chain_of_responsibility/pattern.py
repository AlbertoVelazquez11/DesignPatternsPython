# src/design_patterns/behavioral/chain_of_responsibility/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class Handler(Protocol):
    def set_next(self, handler: Handler) -> Handler: ...
    def handle(self, payload: dict[str, str]) -> str: ...


@dataclass
class BaseHandler:
    _next: Handler | None = None

    def set_next(self, handler: Handler) -> Handler:
        self._next = handler
        return handler

    def handle(self, payload: dict[str, str]) -> str:
        if self._next is None:
            return 'no handler processed request'
        return self._next.handle(payload)


@dataclass
class AuthHandler(BaseHandler):
    def handle(self, payload: dict[str, str]) -> str:
        if payload.get('token') != 'ok':
            return 'auth failed'
        return super().handle(payload)


@dataclass
class ValidationHandler(BaseHandler):
    def handle(self, payload: dict[str, str]) -> str:
        if not payload.get('email'):
            return 'validation failed: email required'
        return super().handle(payload)


@dataclass
class BusinessHandler(BaseHandler):
    def handle(self, payload: dict[str, str]) -> str:
        return f"processed for {payload['email']}"
