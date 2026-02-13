# src/design_patterns/creational/prototype/example.py
from __future__ import annotations

from design_patterns.creational.prototype.pattern import DocumentTemplate, TemplateRegistry


def run() -> None:
    base_invoice = DocumentTemplate(
        title="Invoice",
        author="Finance Team",
        metadata={"version": "1.0", "lang": "en"},
        sections=["Header", "Line Items", "Totals", "Footer"],
    )

    base_report = DocumentTemplate(
        title="Weekly Report",
        author="Ops",
        metadata={"version": "2.1", "lang": "es"},
        sections=["Resumen", "KPIs", "Riesgos", "Acciones"],
    )

    registry = TemplateRegistry(
        _templates={
            "invoice": base_invoice,
            "report": base_report,
        }
    )

    print("Registry keys:", registry.keys())
    print()

    # Crear un documento a partir del prototipo y personalizarlo
    inv_a = registry.create("invoice")
    inv_a.metadata["customer"] = "ACME"
    inv_a.sections.append("Payment Instructions")

    inv_b = registry.create("invoice")
    inv_b.metadata["customer"] = "Globex"
    inv_b.sections.remove("Footer")

    print("A:", inv_a)
    print("B:", inv_b)
    print()
    print("Base prototype unchanged:", base_invoice)  # No debe reflejar cambios de A/B

    # Variante usando overrides
    rep = registry.create("report").with_overrides(author="Azra")
    rep.sections.append("Notas")
    print()
    print("Report:", rep)


if __name__ == "__main__":
    run()
