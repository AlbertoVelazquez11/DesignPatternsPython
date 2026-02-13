# src/design_patterns/structural/facade/pattern.py
from __future__ import annotations

from dataclasses import dataclass


# Subsystems
@dataclass(frozen=True)
class VideoReader:
    def read(self, path: str) -> str:
        return f'read:{path}'


@dataclass(frozen=True)
class CodecDetector:
    def detect(self, data: str) -> str:
        if data.endswith('.mov'):
            return 'mov'
        return 'mp4'


@dataclass(frozen=True)
class VideoEncoder:
    def encode(self, data: str, from_codec: str, to_codec: str) -> str:
        return f'encoded({from_codec}->{to_codec}):{data}'


@dataclass(frozen=True)
class VideoWriter:
    def write(self, target_path: str, encoded_data: str) -> str:
        return f'written:{target_path}:{encoded_data}'


# Facade
@dataclass(frozen=True)
class VideoConverterFacade:
    reader: VideoReader
    detector: CodecDetector
    encoder: VideoEncoder
    writer: VideoWriter

    def convert(self, input_path: str, output_path: str, target_codec: str) -> str:
        raw = self.reader.read(input_path)
        source_codec = self.detector.detect(input_path)
        encoded = self.encoder.encode(raw, source_codec, target_codec)
        return self.writer.write(output_path, encoded)
