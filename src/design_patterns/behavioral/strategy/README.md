# Strategy (Comportamiento)

## Intención
Definir una familia de algoritmos, encapsular cada uno y hacerlos intercambiables en tiempo de ejecución.

## Cuándo usarlo
- Cuando tienes varias variantes de un comportamiento (cálculo, validación, exportación, etc.).
- Cuando quieres evitar `if/elif` grandes por tipo de comportamiento.

## Estructura mínima
- `PricingStrategy`: contrato (Protocol)
- Implementaciones: `NoDiscount`, `PercentageDiscount`, `FixedDiscount`
- Contexto: `ShoppingCart` (usa una estrategia y permite cambiarla)

## Ejecutar
```bash
python -m design_patterns.behavioral.strategy.example
