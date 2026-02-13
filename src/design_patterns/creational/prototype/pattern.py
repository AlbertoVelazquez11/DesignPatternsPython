# src/design_patterns/creational/prototype/pattern.py
from __future__ import annotations
from typing import Any

from dataclasses import dataclass, field, replace
from typing import Protocol


class Prototype(Protocol):
    def clone(self) -> Prototype:
        """Crea una copia independiente del prototipo."""


@dataclass
class DocumentTemplate(Prototype):
    """
    Prototipo con estado mutable (sections). El clone() debe ser 'deep-ish' para evitar
    compartir referencias mutables entre copias.
    """
    title: str
    author: str
    metadata: dict[str, str] = field(default_factory=dict)
    sections: list[str] = field(default_factory=list)

    def clone(self) -> DocumentTemplate:
        # Copias defensivas: evita compartir dict/list entre instancias
        return DocumentTemplate(
            title=self.title,
            author=self.author,
            metadata=dict(self.metadata),
            sections=list(self.sections),
        )

    def with_overrides(self, **changes: Any) -> DocumentTemplate:
        """
        Variante conveniente usando dataclasses.replace para cambiar campos simples,
        pero asegurando copias defensivas en metadata/sections si no se reemplazan.
        """
        base = self.clone()
        return replace(base, **changes)


@dataclass(frozen=True)
class TemplateRegistry:
    """
    Registro de prototipos: el cliente pide clones por clave.
    """
    _templates: dict[str, DocumentTemplate]

    def create(self, key: str) -> DocumentTemplate:
        try:
            return self._templates[key].clone()
        except KeyError as e:
            raise KeyError(f"Template no registrado: {key!r}") from e

    def keys(self) -> list[str]:
        return sorted(self._templates.keys())
