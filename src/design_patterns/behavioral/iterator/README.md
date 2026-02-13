# Iterator (Comportamiento)

## Intencion
Proveer una forma de recorrer una coleccion sin exponer su representacion interna.

## Cuando usarlo
- Cuando quieres multiples recorridos sobre la misma coleccion.
- Cuando quieres separar logica de iteracion y estructura de datos.

## Estructura minima
- Iterator: `WordsIterator`
- Aggregate: `WordsCollection`

## Ejecutar
```bash
python -m design_patterns.behavioral.iterator.example
```
