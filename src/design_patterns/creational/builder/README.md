# Builder (Creacional)

## Intención
Separar la construcción de un objeto complejo de su representación, permitiendo construir
paso a paso y producir distintas variantes con el mismo proceso.

## Cuándo usarlo
- Cuando un objeto tiene muchas opciones/parametrizaciones (evitar constructores enormes).
- Cuando quieres un proceso de construcción **fluido** y legible.
- Cuando quieres “recetas” reutilizables (Director) para construir variantes.

## Estructura en este ejemplo
- Product: `HttpRequest` (inmutable)
- Concrete Builder: `DefaultHttpRequestBuilder` (API fluida)
- Director: `RequestDirector` (recetas opcionales)

## Ejecutar
```bash
python -m design_patterns.creational.builder.example
