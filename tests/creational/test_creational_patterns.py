from __future__ import annotations

import pytest

from design_patterns.creational.abstract_factory.pattern import factory_from_os, render_screen
from design_patterns.creational.builder.pattern import DefaultHttpRequestBuilder, RequestDirector
from design_patterns.creational.factory_method.pattern import (
    EmailNotificationService,
    SMSNotificationService,
    service_from_channel,
)
from design_patterns.creational.prototype.pattern import DocumentTemplate, TemplateRegistry
from design_patterns.creational.singleton.pattern import AppConfig, get_config


def test_abstract_factory_renders_windows_components() -> None:
    output = render_screen(factory_from_os('win'))
    assert output[0] == 'WindowsButton[render]'
    assert output[2] == 'WindowsCheckbox[render:unchecked]'


def test_builder_director_creates_json_post_request() -> None:
    request = RequestDirector().build_json_post(
        builder=DefaultHttpRequestBuilder(),
        url='https://api.example.com/items',
        json_body='{"ok":true}',
    )

    assert request.method == 'POST'
    assert request.headers['Content-Type'] == 'application/json'
    assert "curl -X POST" in request.as_curl()


def test_factory_method_selects_service_by_channel() -> None:
    assert isinstance(service_from_channel('email'), EmailNotificationService)
    assert isinstance(service_from_channel('sms'), SMSNotificationService)



def test_factory_method_rejects_unknown_channel() -> None:
    with pytest.raises(ValueError):
        service_from_channel('push')


def test_prototype_clone_is_independent_from_original() -> None:
    base = DocumentTemplate(
        title='Invoice',
        author='Team',
        metadata={'version': '1'},
        sections=['Header', 'Footer'],
    )
    registry = TemplateRegistry(_templates={'invoice': base})

    clone = registry.create('invoice')
    clone.metadata['customer'] = 'ACME'
    clone.sections.append('Body')

    assert 'customer' not in base.metadata
    assert base.sections == ['Header', 'Footer']


def test_singleton_returns_same_instance_and_preserves_first_init() -> None:
    AppConfig._instance = None

    config_a = AppConfig(env='prod', debug=False)
    config_b = get_config()
    config_c = AppConfig(env='dev', debug=True)

    assert config_a is config_b is config_c
    assert config_c.env == 'prod'
    assert config_c.debug is False
