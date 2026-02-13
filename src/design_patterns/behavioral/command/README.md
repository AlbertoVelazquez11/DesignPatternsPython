# Command (Comportamiento)

## Intencion
Encapsular una solicitud como un objeto para parametrizar clientes y desacoplar invocador/receptor.

## Cuando usarlo
- Cuando quieres ejecutar acciones diferidas o registrar historial.
- Cuando necesitas deshacer/rehacer o colas de tareas.

## Estructura minima
- Command: `Command`
- Concrete Commands: `TurnOnCommand`, `TurnOffCommand`
- Receiver: `Light`
- Invoker: `RemoteControl`

## Ejecutar
```bash
python -m design_patterns.behavioral.command.example
```
