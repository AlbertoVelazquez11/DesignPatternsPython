# src/design_patterns/behavioral/observer/example.py
from __future__ import annotations

from design_patterns.behavioral.observer.pattern import EmailSubscriber, NewsPublisher, SMSSubscriber


def run() -> None:
    publisher = NewsPublisher()
    email = EmailSubscriber('ana@example.com')
    sms = SMSSubscriber('+521111111111')

    publisher.subscribe(email)
    publisher.subscribe(sms)

    for event in publisher.publish('Nuevo curso disponible'):
        print(event)


if __name__ == '__main__':
    run()
