# Visitor (Comportamiento)

## Intencion
Representar una operacion que se ejecuta sobre elementos de una estructura sin modificar sus clases.

## Cuando usarlo
- Cuando necesitas agregar operaciones sobre una jerarquia estable de clases.
- Cuando no quieres llenar las clases de elementos con operaciones no relacionadas.

## Estructura minima
- Visitor: `ShapeVisitor`, `AreaVisitor`
- Elements: `Circle`, `Rectangle`

## Ejecutar
```bash
python -m design_patterns.behavioral.visitor.example
```
