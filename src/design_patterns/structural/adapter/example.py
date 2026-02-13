# src/design_patterns/structural/adapter/example.py
from __future__ import annotations

from design_patterns.structural.adapter.pattern import LegacyBankAPI, LegacyBankAdapter, checkout


def run() -> None:
    legacy = LegacyBankAPI()
    gateway = LegacyBankAdapter(bank=legacy, currency="MXN")

    tx_id = checkout(gateway, customer_id="cust-123", total_cents=2599)
    print("TX:", tx_id)


if __name__ == "__main__":
    run()
