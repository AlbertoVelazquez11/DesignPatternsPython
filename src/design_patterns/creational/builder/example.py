# src/design_patterns/creational/builder/example.py
from __future__ import annotations

from design_patterns.creational.builder.pattern import DefaultHttpRequestBuilder, RequestDirector


def run() -> None:
    # Uso directo del builder (fluido)
    req1 = (
        DefaultHttpRequestBuilder()
        .set_method("GET")
        .set_url("https://api.example.com/users")
        .add_query("page", "1")
        .add_header("Accept", "application/json")
        .build()
    )
    print("REQ1:", req1)
    print("REQ1 curl:", req1.as_curl())
    print()

    # Uso con Director (recetas reutilizables)
    director = RequestDirector()
    req2 = director.build_json_post(
        DefaultHttpRequestBuilder(),
        url="https://api.example.com/users",
        json_body='{"name":"Azra"}',
    )
    print("REQ2:", req2)
    print("REQ2 curl:", req2.as_curl())
    print()

    req3 = director.build_authenticated_get(
        DefaultHttpRequestBuilder(),
        url="https://api.example.com/me",
        token="fake-token-123",
    )
    print("REQ3:", req3)
    print("REQ3 curl:", req3.as_curl())


if __name__ == "__main__":
    run()
