# Memento (Comportamiento)

## Intencion
Capturar y externalizar el estado de un objeto para restaurarlo despues sin violar encapsulamiento.

## Cuando usarlo
- Cuando necesitas undo/redo.
- Cuando quieres snapshots del estado interno de un objeto.

## Estructura minima
- Originator: `TextEditor`
- Memento: `EditorMemento`
- Caretaker: `History`

## Ejecutar
```bash
python -m design_patterns.behavioral.memento.example
```
