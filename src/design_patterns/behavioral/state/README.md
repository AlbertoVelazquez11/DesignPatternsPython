# State (Comportamiento)

## Intencion
Permitir que un objeto altere su comportamiento cuando su estado interno cambia.

## Cuando usarlo
- Cuando el comportamiento depende fuertemente del estado actual.
- Cuando tienes muchos condicionales por estado.

## Estructura minima
- State: `TrafficLightState`
- Concrete States: `RedState`, `GreenState`, `YellowState`
- Context: `TrafficLight`

## Ejecutar
```bash
python -m design_patterns.behavioral.state.example
```
