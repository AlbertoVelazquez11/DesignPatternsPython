from __future__ import annotations

import pytest

from design_patterns.structural.adapter.pattern import LegacyBankAPI, LegacyBankAdapter, checkout
from design_patterns.structural.bridge.pattern import AdvancedRemoteControl, TV
from design_patterns.structural.composite.pattern import FileLeaf, FolderComposite
from design_patterns.structural.decorator.pattern import (
    InMemoryDataSource,
    PrefixDecorator,
    TrimDecorator,
    UppercaseDecorator,
)
from design_patterns.structural.facade.pattern import (
    CodecDetector,
    VideoConverterFacade,
    VideoEncoder,
    VideoReader,
    VideoWriter,
)
from design_patterns.structural.flyweight.pattern import Glyph, TextStyleFactory
from design_patterns.structural.proxy.pattern import CachedImageProxy


def test_adapter_translates_cents_to_units() -> None:
    gateway = LegacyBankAdapter(bank=LegacyBankAPI(), currency='MXN')
    tx = checkout(gateway, customer_id='cust-1', total_cents=2599)
    assert tx == 'LEGACY-cust-1-25.99-MXN'


def test_adapter_rejects_negative_amount() -> None:
    gateway = LegacyBankAdapter(bank=LegacyBankAPI())
    with pytest.raises(ValueError):
        gateway.charge('cust-1', -1)


def test_bridge_controls_device_independently() -> None:
    tv = TV()
    remote = AdvancedRemoteControl(device=tv)

    remote.toggle_power()
    remote.volume_up()
    remote.mute()

    assert tv.is_enabled() is True
    assert tv.get_volume() == 0


def test_composite_computes_aggregate_size() -> None:
    root = FolderComposite('project')
    root.add(FileLeaf('a.py', 100))
    sub = FolderComposite('src')
    sub.add(FileLeaf('b.py', 50))
    root.add(sub)

    assert root.size() == 150
    assert root.render()[0] == '+ project/ (150B)'


def test_decorator_chain_applies_transformations() -> None:
    source = InMemoryDataSource()
    decorated = UppercaseDecorator(PrefixDecorator(TrimDecorator(source), prefix='[X] '))

    decorated.write('   hola  ')

    assert decorated.read() == '[X] HOLA'


def test_facade_exposes_simple_conversion_api() -> None:
    facade = VideoConverterFacade(
        reader=VideoReader(),
        detector=CodecDetector(),
        encoder=VideoEncoder(),
        writer=VideoWriter(),
    )

    result = facade.convert('input.mov', 'output.mp4', target_codec='mp4')
    assert result == 'written:output.mp4:encoded(mov->mp4):read:input.mov'


def test_flyweight_reuses_cached_styles() -> None:
    factory = TextStyleFactory()

    style_a = factory.get_style('Arial', 12, False)
    style_b = factory.get_style('Arial', 12, False)
    glyph = Glyph('a', 0, style_a)

    assert style_a is style_b
    assert factory.count() == 1
    assert glyph.render() == "[0] 'a' Arial 12px normal"


def test_proxy_loads_real_subject_once() -> None:
    proxy = CachedImageProxy('photo.png')

    first = proxy.display()
    second = proxy.display()

    assert first == 'load:photo.png -> display:photo.png'
    assert second == 'display:photo.png'
