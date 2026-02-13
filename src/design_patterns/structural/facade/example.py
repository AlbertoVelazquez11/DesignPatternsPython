# src/design_patterns/structural/facade/example.py
from __future__ import annotations

from design_patterns.structural.facade.pattern import (
    CodecDetector,
    VideoConverterFacade,
    VideoEncoder,
    VideoReader,
    VideoWriter,
)


def run() -> None:
    converter = VideoConverterFacade(
        reader=VideoReader(),
        detector=CodecDetector(),
        encoder=VideoEncoder(),
        writer=VideoWriter(),
    )

    result = converter.convert('input.mov', 'output.mp4', target_codec='mp4')
    print(result)


if __name__ == '__main__':
    run()
