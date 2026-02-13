# Flyweight (Estructural)

## Intencion
Reducir uso de memoria compartiendo estado intrinseco comun entre muchos objetos finos.

## Cuando usarlo
- Cuando tienes muchos objetos parecidos y el costo de memoria crece demasiado.
- Cuando puedes separar estado intrinseco (compartible) de extrinseco (contexto).

## Estructura en este ejemplo
- Flyweight: `TextStyle`
- Flyweight Factory: `TextStyleFactory`
- Context: `Glyph` (char y posicion como estado extrinseco)

## Ejecutar
```bash
python -m design_patterns.structural.flyweight.example
```
