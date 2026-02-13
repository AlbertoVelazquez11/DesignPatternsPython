# src/design_patterns/creational/singleton/pattern.py
from __future__ import annotations

from typing import Any


class AppConfig:
    """
    Singleton: asegura una sola instancia compartida de configuracion.
    """

    _instance: AppConfig | None = None

    def __new__(cls, *args: Any, **kwargs: Any) -> AppConfig:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, env: str = "dev", debug: bool = True) -> None:
        # Evita reconfigurar la instancia cuando se vuelve a "instanciar"
        if getattr(self, "_initialized", False):
            return

        self.env = env
        self.debug = debug
        self._values: dict[str, str] = {}
        self._initialized = True

    def set_value(self, key: str, value: str) -> None:
        self._values[key] = value

    def get_value(self, key: str, default: str | None = None) -> str | None:
        return self._values.get(key, default)


def get_config() -> AppConfig:
    """Punto unico de acceso para clientes."""
    return AppConfig()
