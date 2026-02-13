# src/design_patterns/creational/builder/pattern.py
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


# Product
@dataclass(frozen=True)
class HttpRequest:
    method: str
    url: str
    headers: dict[str, str] = field(default_factory=dict)
    query: dict[str, str] = field(default_factory=dict)
    body: str | None = None
    timeout_seconds: float = 10.0

    def as_curl(self) -> str:
        parts: list[str] = ["curl", "-X", self.method.upper(), f"'{self.url}'"]
        for k, v in self.headers.items():
            parts.extend(["-H", f"'{k}: {v}'"])
        if self.body is not None:
            parts.extend(["-d", f"'{self.body}'"])
        return " ".join(parts)


# Builder interface
class HttpRequestBuilder(Protocol):
    def set_method(self, method: str) -> HttpRequestBuilder: ...
    def set_url(self, url: str) -> HttpRequestBuilder: ...
    def add_header(self, key: str, value: str) -> HttpRequestBuilder: ...
    def add_query(self, key: str, value: str) -> HttpRequestBuilder: ...
    def set_body(self, body: str | None) -> HttpRequestBuilder: ...
    def set_timeout(self, seconds: float) -> HttpRequestBuilder: ...
    def build(self) -> HttpRequest: ...


# Concrete Builder
@dataclass
class DefaultHttpRequestBuilder:
    _method: str = "GET"
    _url: str = "https://example.com"
    _headers: dict[str, str] = field(default_factory=dict)
    _query: dict[str, str] = field(default_factory=dict)
    _body: str | None = None
    _timeout_seconds: float = 10.0

    def set_method(self, method: str) -> DefaultHttpRequestBuilder:
        m = method.strip().upper()
        if not m:
            raise ValueError("method no puede ser vacío")
        self._method = m
        return self

    def set_url(self, url: str) -> DefaultHttpRequestBuilder:
        u = url.strip()
        if not (u.startswith("http://") or u.startswith("https://")):
            raise ValueError("url debe iniciar con http:// o https://")
        self._url = u
        return self

    def add_header(self, key: str, value: str) -> DefaultHttpRequestBuilder:
        k = key.strip()
        if not k:
            raise ValueError("header key no puede ser vacío")
        self._headers[k] = value
        return self

    def add_query(self, key: str, value: str) -> DefaultHttpRequestBuilder:
        k = key.strip()
        if not k:
            raise ValueError("query key no puede ser vacío")
        self._query[k] = value
        return self

    def set_body(self, body: str | None) -> DefaultHttpRequestBuilder:
        self._body = body
        return self

    def set_timeout(self, seconds: float) -> DefaultHttpRequestBuilder:
        if seconds <= 0:
            raise ValueError("timeout debe ser > 0")
        self._timeout_seconds = seconds
        return self

    def build(self) -> HttpRequest:
        # Copias defensivas para que el producto sea inmutable y seguro
        return HttpRequest(
            method=self._method,
            url=self._url,
            headers=dict(self._headers),
            query=dict(self._query),
            body=self._body,
            timeout_seconds=self._timeout_seconds,
        )


# Director (opcional, pero didáctico)
@dataclass(frozen=True)
class RequestDirector:
    def build_json_post(
        self, builder: HttpRequestBuilder, url: str, json_body: str
    ) -> HttpRequest:
        return (
            builder.set_method("POST")
            .set_url(url)
            .add_header("Content-Type", "application/json")
            .set_body(json_body)
            .set_timeout(15.0)
            .build()
        )

    def build_authenticated_get(
        self, builder: HttpRequestBuilder, url: str, token: str
    ) -> HttpRequest:
        return (
            builder.set_method("GET")
            .set_url(url)
            .add_header("Authorization", f"Bearer {token}")
            .set_timeout(5.0)
            .build()
        )
