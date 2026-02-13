# src/design_patterns/structural/adapter/pattern.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


# Target (lo que el cliente espera)
class PaymentGateway(Protocol):
    def charge(self, customer_id: str, amount_cents: int) -> str:
        """Cobra en centavos y devuelve un id de transacción."""


# Adaptee (API incompatible / de terceros)
@dataclass(frozen=True)
class LegacyBankAPI:
    def make_payment(self, user: str, amount: float, currency: str) -> str:
        # amount en unidades (no centavos), currency requerido
        return f"LEGACY-{user}-{amount:.2f}-{currency}"


# Adapter (traduce Target <-> Adaptee)
@dataclass(frozen=True)
class LegacyBankAdapter:
    bank: LegacyBankAPI
    currency: str = "USD"

    def charge(self, customer_id: str, amount_cents: int) -> str:
        if amount_cents < 0:
            raise ValueError("amount_cents debe ser >= 0")
        amount_units = amount_cents / 100.0
        return self.bank.make_payment(user=customer_id, amount=amount_units, currency=self.currency)


# Client
def checkout(gateway: PaymentGateway, customer_id: str, total_cents: int) -> str:
    return gateway.charge(customer_id, total_cents)
