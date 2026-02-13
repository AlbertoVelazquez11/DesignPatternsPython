from __future__ import annotations

import pytest

from design_patterns.behavioral.chain_of_responsibility.pattern import (
    AuthHandler,
    BusinessHandler,
    ValidationHandler,
)
from design_patterns.behavioral.command.pattern import Light, RemoteControl, TurnOffCommand, TurnOnCommand
from design_patterns.behavioral.interpreter.pattern import Add, Number, Subtract
from design_patterns.behavioral.iterator.pattern import WordsCollection
from design_patterns.behavioral.mediator.pattern import ChatRoomMediator, User
from design_patterns.behavioral.memento.pattern import History, TextEditor
from design_patterns.behavioral.observer.pattern import EmailSubscriber, NewsPublisher, SMSSubscriber
from design_patterns.behavioral.state.pattern import TrafficLight
from design_patterns.behavioral.strategy.pattern import (
    FixedDiscount,
    NoDiscount,
    PercentageDiscount,
    ShoppingCart,
)
from design_patterns.behavioral.template_method.pattern import DashExporter, UppercaseExporter
from design_patterns.behavioral.visitor.pattern import AreaVisitor, Circle, Rectangle


def test_strategy_switches_algorithms() -> None:
    cart = ShoppingCart(base_price=100.0, strategy=NoDiscount())
    assert cart.checkout() == 100.0

    cart.set_strategy(PercentageDiscount(percent=0.15))
    assert cart.checkout() == 85.0

    cart.set_strategy(FixedDiscount(amount=20.0))
    assert cart.checkout() == 80.0


def test_strategy_rejects_invalid_percent() -> None:
    with pytest.raises(ValueError):
        PercentageDiscount(percent=1.5).final_price(100)


def test_chain_of_responsibility_processes_in_order() -> None:
    auth = AuthHandler()
    validation = ValidationHandler()
    business = BusinessHandler()
    auth.set_next(validation).set_next(business)

    assert auth.handle({'token': 'bad', 'email': 'a@x.com'}) == 'auth failed'
    assert auth.handle({'token': 'ok'}) == 'validation failed: email required'
    assert auth.handle({'token': 'ok', 'email': 'a@x.com'}) == 'processed for a@x.com'


def test_command_executes_receiver_actions_and_tracks_history() -> None:
    light = Light()
    remote = RemoteControl()

    assert remote.submit(TurnOnCommand(light)) == 'light on'
    assert remote.submit(TurnOffCommand(light)) == 'light off'
    assert remote.history == ['light on', 'light off']


def test_interpreter_evaluates_expression_tree() -> None:
    expr = Subtract(Add(Number(10), Number(4)), Number(3))
    assert expr.interpret() == 11


def test_iterator_supports_forward_and_reverse_iteration() -> None:
    collection = WordsCollection(['uno', 'dos', 'tres'])
    assert list(collection) == ['uno', 'dos', 'tres']
    assert list(collection.reverse_iter()) == ['tres', 'dos', 'uno']


def test_mediator_routes_message_to_other_users() -> None:
    mediator = ChatRoomMediator()
    mediator.register('Ana')
    mediator.register('Luis')
    mediator.register('Mia')

    ana = User('Ana', mediator)
    assert ana.send('Hola') == ['to=Luis: Ana> Hola', 'to=Mia: Ana> Hola']


def test_memento_restores_previous_state() -> None:
    editor = TextEditor()
    history = History()

    editor.write('Hola')
    history.push(editor.save())
    editor.write(' Mundo')

    assert editor.content() == 'Hola Mundo'

    editor.restore(history.pop())
    assert editor.content() == 'Hola'


def test_memento_history_pop_raises_when_empty() -> None:
    with pytest.raises(IndexError):
        History().pop()


def test_observer_notifies_active_subscribers() -> None:
    publisher = NewsPublisher()
    email = EmailSubscriber('ana@example.com')
    sms = SMSSubscriber('+521111111111')

    publisher.subscribe(email)
    publisher.subscribe(sms)
    publisher.unsubscribe(email)

    assert publisher.publish('Evento') == ['sms->+521111111111: Evento']


def test_state_cycles_through_traffic_light_values() -> None:
    light = TrafficLight()
    assert light.current() == 'RED'
    assert light.step() == 'GREEN'
    assert light.step() == 'YELLOW'
    assert light.step() == 'RED'


def test_template_method_changes_steps_in_subclasses() -> None:
    raw = 'uno, dos, tres'
    assert UppercaseExporter().export(raw) == 'UNO\nDOS\nTRES'
    assert DashExporter().export(raw) == 'uno - dos - tres'


def test_visitor_applies_operation_without_modifying_elements() -> None:
    visitor = AreaVisitor()
    assert Circle(3).accept(visitor) == 'circle area=28.27'
    assert Rectangle(4, 5).accept(visitor) == 'rectangle area=20.00'
