# Chain of Responsibility (Comportamiento)

## Intencion
Pasar una solicitud por una cadena de manejadores hasta que alguno la procese.

## Cuando usarlo
- Cuando varios objetos pueden manejar una solicitud.
- Cuando quieres desacoplar emisor y receptor.

## Estructura minima
- Handler: `Handler` / `BaseHandler`
- Concrete Handlers: `AuthHandler`, `ValidationHandler`, `BusinessHandler`

## Ejecutar
```bash
python -m design_patterns.behavioral.chain_of_responsibility.example
```
