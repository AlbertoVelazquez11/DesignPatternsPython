# src/design_patterns/creational/singleton/example.py
from __future__ import annotations

from design_patterns.creational.singleton.pattern import AppConfig, get_config


def run() -> None:
    config_a = AppConfig(env="prod", debug=False)
    config_a.set_value("db_host", "localhost")

    config_b = get_config()
    config_b.set_value("api_url", "https://api.example.com")

    print("Same instance:", config_a is config_b)
    print("config_a.env:", config_a.env)
    print("config_b.env:", config_b.env)
    print("db_host:", config_b.get_value("db_host"))
    print("api_url:", config_a.get_value("api_url"))


if __name__ == "__main__":
    run()
