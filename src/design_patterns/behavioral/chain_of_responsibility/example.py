# src/design_patterns/behavioral/chain_of_responsibility/example.py
from __future__ import annotations

from design_patterns.behavioral.chain_of_responsibility.pattern import (
    AuthHandler,
    BusinessHandler,
    ValidationHandler,
)


def run() -> None:
    auth = AuthHandler()
    validation = ValidationHandler()
    business = BusinessHandler()
    auth.set_next(validation).set_next(business)

    print(auth.handle({'token': 'bad', 'email': 'a@x.com'}))
    print(auth.handle({'token': 'ok'}))
    print(auth.handle({'token': 'ok', 'email': 'a@x.com'}))


if __name__ == '__main__':
    run()
