# src/design_patterns/creational/abstract_factory/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# Abstract Products
class Button(Protocol):
    def render(self) -> str: ...
    def on_click(self) -> str: ...


class Checkbox(Protocol):
    def render(self) -> str: ...
    def toggle(self) -> str: ...


# Concrete Products (Windows)
@dataclass(frozen=True)
class WindowsButton:
    def render(self) -> str:
        return "WindowsButton[render]"

    def on_click(self) -> str:
        return "WindowsButton[click]"


@dataclass(frozen=True)
class WindowsCheckbox:
    checked: bool = False

    def render(self) -> str:
        state = "checked" if self.checked else "unchecked"
        return f"WindowsCheckbox[render:{state}]"

    def toggle(self) -> str:
        new_state = not self.checked
        return f"WindowsCheckbox[toggle:{'checked' if new_state else 'unchecked'}]"


# Concrete Products (Mac)
@dataclass(frozen=True)
class MacButton:
    def render(self) -> str:
        return "MacButton[render]"

    def on_click(self) -> str:
        return "MacButton[click]"


@dataclass(frozen=True)
class MacCheckbox:
    checked: bool = False

    def render(self) -> str:
        state = "checked" if self.checked else "unchecked"
        return f"MacCheckbox[render:{state}]"

    def toggle(self) -> str:
        new_state = not self.checked
        return f"MacCheckbox[toggle:{'checked' if new_state else 'unchecked'}]"


# Abstract Factory
class GUIFactory(Protocol):
    def create_button(self) -> Button: ...
    def create_checkbox(self) -> Checkbox: ...


# Concrete Factories
@dataclass(frozen=True)
class WindowsFactory:
    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox(checked=False)


@dataclass(frozen=True)
class MacFactory:
    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox(checked=True)


# Client
def render_screen(factory: GUIFactory) -> list[str]:
    """
    El cliente trabaja contra abstracciones (Button/Checkbox),
    y no conoce las clases concretas.
    """
    button = factory.create_button()
    checkbox = factory.create_checkbox()

    output: list[str] = []
    output.append(button.render())
    output.append(button.on_click())
    output.append(checkbox.render())
    output.append(checkbox.toggle())
    return output


def factory_from_os(os_name: str) -> GUIFactory:
    normalized = os_name.strip().lower()
    if normalized in {"windows", "win", "win32"}:
        return WindowsFactory()
    if normalized in {"mac", "macos", "osx"}:
        return MacFactory()
    raise ValueError(f"OS no soportado: {os_name!r}")
