# src/design_patterns/structural/composite/pattern.py
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


# Component
class FileSystemNode(Protocol):
    def size(self) -> int: ...
    def render(self, indent: int = 0) -> list[str]: ...


# Leaf
@dataclass(frozen=True)
class FileLeaf:
    name: str
    bytes_size: int

    def size(self) -> int:
        return self.bytes_size

    def render(self, indent: int = 0) -> list[str]:
        return [f"{' ' * indent}- {self.name} ({self.bytes_size}B)"]


# Composite
@dataclass
class FolderComposite:
    name: str
    children: list[FileSystemNode] = field(default_factory=list)

    def add(self, node: FileSystemNode) -> None:
        self.children.append(node)

    def size(self) -> int:
        return sum(child.size() for child in self.children)

    def render(self, indent: int = 0) -> list[str]:
        lines = [f"{' ' * indent}+ {self.name}/ ({self.size()}B)"]
        for child in self.children:
            lines.extend(child.render(indent + 2))
        return lines
