# Mediator (Comportamiento)

## Intencion
Definir un objeto que encapsula como interactuan otros objetos para reducir acoplamiento.

## Cuando usarlo
- Cuando muchos objetos se comunican entre si y la red de dependencias crece.
- Cuando quieres centralizar reglas de colaboracion.

## Estructura minima
- Mediator: `Mediator`, `ChatRoomMediator`
- Colleagues: `User`

## Ejecutar
```bash
python -m design_patterns.behavioral.mediator.example
```
