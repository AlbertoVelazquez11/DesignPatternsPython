# src/design_patterns/structural/composite/example.py
from __future__ import annotations

from design_patterns.structural.composite.pattern import FileLeaf, FolderComposite


def run() -> None:
    src = FolderComposite('src')
    src.add(FileLeaf('main.py', 1200))
    src.add(FileLeaf('utils.py', 800))

    tests = FolderComposite('tests')
    tests.add(FileLeaf('test_main.py', 900))

    root = FolderComposite('project')
    root.add(src)
    root.add(tests)
    root.add(FileLeaf('README.md', 300))

    print('\n'.join(root.render()))


if __name__ == '__main__':
    run()
