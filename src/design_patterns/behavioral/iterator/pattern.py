# src/design_patterns/behavioral/iterator/pattern.py
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class WordsIterator:
    _items: list[str]
    _index: int = 0

    def __iter__(self) -> WordsIterator:
        return self

    def __next__(self) -> str:
        if self._index >= len(self._items):
            raise StopIteration
        value = self._items[self._index]
        self._index += 1
        return value


@dataclass(frozen=True)
class WordsCollection:
    items: list[str]

    def __iter__(self) -> WordsIterator:
        return WordsIterator(self.items)

    def reverse_iter(self) -> WordsIterator:
        return WordsIterator(list(reversed(self.items)))
