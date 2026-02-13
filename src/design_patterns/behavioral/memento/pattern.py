# src/design_patterns/behavioral/memento/pattern.py
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class EditorMemento:
    text: str


@dataclass
class TextEditor:
    _text: str = ''

    def write(self, value: str) -> None:
        self._text += value

    def content(self) -> str:
        return self._text

    def save(self) -> EditorMemento:
        return EditorMemento(text=self._text)

    def restore(self, memento: EditorMemento) -> None:
        self._text = memento.text


@dataclass
class History:
    _states: list[EditorMemento] = field(default_factory=list)

    def push(self, memento: EditorMemento) -> None:
        self._states.append(memento)

    def pop(self) -> EditorMemento:
        if not self._states:
            raise IndexError('history is empty')
        return self._states.pop()
