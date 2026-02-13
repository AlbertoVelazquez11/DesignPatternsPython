# Decorator (Estructural)

## Intención
Agregar responsabilidades a un objeto de forma dinámica, envolviéndolo en “capas” (wrappers),
sin modificar la clase original.

## Cuándo usarlo
- Cuando quieres combinar features (logging, cache, validación, formato) sin herencia explosiva.
- Cuando necesitas agregar/quitar comportamiento en runtime.

## Estructura en este ejemplo
- Component: `DataSource`
- Concrete Component: `InMemoryDataSource`
- Base Decorator: `DataSourceDecorator`
- Decorators: `TrimDecorator`, `PrefixDecorator`, `UppercaseDecorator`

## Ejecutar
```bash
python -m design_patterns.structural.decorator.example
