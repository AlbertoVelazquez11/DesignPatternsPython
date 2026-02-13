# Template Method (Comportamiento)

## Intencion
Definir el esqueleto de un algoritmo en una operacion, dejando ciertos pasos a subclases.

## Cuando usarlo
- Cuando varias clases comparten flujo general pero difieren en pasos puntuales.
- Cuando quieres reusar estructura y variar implementaciones.

## Estructura minima
- Abstract Class: `BaseExporter` (`export` como template method)
- Concrete Classes: `UppercaseExporter`, `DashExporter`

## Ejecutar
```bash
python -m design_patterns.behavioral.template_method.example
```
