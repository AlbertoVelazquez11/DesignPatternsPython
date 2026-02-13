# Observer (Comportamiento)

## Intencion
Definir una dependencia uno-a-muchos para notificar automaticamente a observadores cuando cambia el sujeto.

## Cuando usarlo
- Cuando varios objetos deben reaccionar a cambios de estado.
- Cuando quieres desacoplar quien publica de quien consume eventos.

## Estructura minima
- Subject: `NewsPublisher`
- Observer: `Observer`
- Concrete Observers: `EmailSubscriber`, `SMSSubscriber`

## Ejecutar
```bash
python -m design_patterns.behavioral.observer.example
```
