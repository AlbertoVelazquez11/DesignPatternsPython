# src/design_patterns/creational/factory_method/example.py
from __future__ import annotations

from design_patterns.creational.factory_method.pattern import service_from_channel


def run() -> None:
    email_service = service_from_channel("email")
    email_service.notify("azra@example.com", "Hola desde Factory Method")

    sms_service = service_from_channel("sms")
    sms_service.notify("+5215555555555", "Mensaje corto")


if __name__ == "__main__":
    run()
