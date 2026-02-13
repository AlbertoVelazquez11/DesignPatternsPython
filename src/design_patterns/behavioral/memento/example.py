# src/design_patterns/behavioral/memento/example.py
from __future__ import annotations

from design_patterns.behavioral.memento.pattern import History, TextEditor


def run() -> None:
    editor = TextEditor()
    history = History()

    editor.write('Hola')
    history.push(editor.save())

    editor.write(' Mundo')
    print('Now:', editor.content())

    editor.restore(history.pop())
    print('Undo:', editor.content())


if __name__ == '__main__':
    run()
