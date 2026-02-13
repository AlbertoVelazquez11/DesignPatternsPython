# Bridge (Estructural)

## Intencion
Separar una abstraccion de su implementacion para que ambas puedan variar de forma independiente.

## Cuando usarlo
- Cuando tienes varias abstracciones y varias implementaciones que podrian combinarse.
- Cuando quieres evitar una explosion de subclases por combinaciones.

## Estructura en este ejemplo
- Implementor: `Device`
- Concrete Implementors: `TV`, `Radio`
- Abstraction: `RemoteControl`
- Refined Abstraction: `AdvancedRemoteControl`

## Ejecutar
```bash
python -m design_patterns.structural.bridge.example
```
