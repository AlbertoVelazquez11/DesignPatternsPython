# scripts/run_one.py
from __future__ import annotations

import argparse
import importlib
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="run_one",
        description="Ejecuta el example.py de un patrón por categoría y nombre.",
    )
    parser.add_argument(
        "category",
        choices=["creational", "structural", "behavioral"],
        help="Categoría del patrón.",
    )
    parser.add_argument(
        "pattern",
        help="Nombre del patrón (carpeta). Ej: factory_method, strategy, adapter...",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="Lista los patrones disponibles en la categoría (requiere que existan carpetas).",
    )

    args = parser.parse_args()

    base_pkg = "design_patterns"
    category = args.category

    if args.list:
        # Listado simple por inspección del filesystem
        from pathlib import Path

        root = Path(__file__).resolve().parents[1]  # proyecto
        patterns_dir = root / "src" / base_pkg / category
        if not patterns_dir.exists():
            print(f"No existe: {patterns_dir}")
            return 2

        patterns = sorted(
            p.name for p in patterns_dir.iterdir() if p.is_dir() and not p.name.startswith("__")
        )
        if not patterns:
            print(f"No hay patrones en {category}.")
            return 0
        print("\n".join(patterns))
        return 0

    module_name = f"{base_pkg}.{category}.{args.pattern}.example"

    try:
        mod = importlib.import_module(module_name)
    except ModuleNotFoundError as e:
        print(f"No pude importar: {module_name}")
        print("Verifica que exista la ruta:")
        print(f"  src/{base_pkg}/{category}/{args.pattern}/example.py")
        print(f"Detalle: {e}")
        return 2

    run = getattr(mod, "run", None)
    if callable(run):
        run()
        return 0

    # Si no hay run(), intenta ejecutar main() o simplemente informa
    main_fn = getattr(mod, "main", None)
    if callable(main_fn):
        return int(main_fn() or 0)

    print(f"El módulo {module_name} no define run() ni main().")
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
