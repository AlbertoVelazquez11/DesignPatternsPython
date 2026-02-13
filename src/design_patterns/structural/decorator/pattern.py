# src/design_patterns/structural/decorator/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# Component
class DataSource(Protocol):
    def read(self) -> str:
        ...

    def write(self, data: str) -> None:
        ...


# Concrete Component
@dataclass
class InMemoryDataSource:
    _data: str = ""

    def read(self) -> str:
        return self._data

    def write(self, data: str) -> None:
        self._data = data


# Base Decorator
@dataclass
class DataSourceDecorator:
    wrappee: DataSource

    def read(self) -> str:
        return self.wrappee.read()

    def write(self, data: str) -> None:
        self.wrappee.write(data)


# Concrete Decorators
@dataclass
class PrefixDecorator(DataSourceDecorator):
    prefix: str = ">> "

    def read(self) -> str:
        return self.prefix + self.wrappee.read()


@dataclass
class UppercaseDecorator(DataSourceDecorator):
    def read(self) -> str:
        return self.wrappee.read().upper()


@dataclass
class TrimDecorator(DataSourceDecorator):
    def write(self, data: str) -> None:
        self.wrappee.write(data.strip())
