# src/design_patterns/structural/flyweight/example.py
from __future__ import annotations

from design_patterns.structural.flyweight.pattern import Glyph, TextStyleFactory


def run() -> None:
    factory = TextStyleFactory()

    title_style = factory.get_style('Arial', 18, True)
    body_style = factory.get_style('Arial', 12, False)
    same_body_style = factory.get_style('Arial', 12, False)

    glyphs = [
        Glyph('H', 0, title_style),
        Glyph('i', 1, title_style),
        Glyph('b', 2, body_style),
        Glyph('y', 3, same_body_style),
    ]

    for glyph in glyphs:
        print(glyph.render())

    print('Shared style object:', body_style is same_body_style)
    print('Flyweights in cache:', factory.count())


if __name__ == '__main__':
    run()
