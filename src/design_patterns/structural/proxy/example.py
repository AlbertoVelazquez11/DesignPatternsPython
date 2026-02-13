# src/design_patterns/structural/proxy/example.py
from __future__ import annotations

from design_patterns.structural.proxy.pattern import CachedImageProxy


def run() -> None:
    image = CachedImageProxy('photo.png')

    print(image.display())
    print(image.display())


if __name__ == '__main__':
    run()
