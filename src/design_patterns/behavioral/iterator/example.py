# src/design_patterns/behavioral/iterator/example.py
from __future__ import annotations

from design_patterns.behavioral.iterator.pattern import WordsCollection


def run() -> None:
    words = WordsCollection(['uno', 'dos', 'tres'])

    print('Forward:', ', '.join(word for word in words))
    print('Reverse:', ', '.join(word for word in words.reverse_iter()))


if __name__ == '__main__':
    run()
