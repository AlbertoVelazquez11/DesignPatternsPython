# Abstract Factory (Creacional)

## Intención
Proveer una interfaz para crear familias de objetos relacionados o dependientes
sin especificar sus clases concretas.

## Cuándo usarlo
- Cuando necesitas crear **familias** de objetos que deben ser compatibles entre sí.
- Cuando quieres cambiar “tema/plataforma/proveedor” sin tocar el código cliente.
- Cuando quieres evitar condicionales dispersos creando objetos relacionados.

## Estructura en este ejemplo
- Abstract Products: `Button`, `Checkbox`
- Concrete Products: `WindowsButton/Checkbox`, `MacButton/Checkbox`
- Abstract Factory: `GUIFactory`
- Concrete Factories: `WindowsFactory`, `MacFactory`
- Client: `render_screen(factory)`

## Ejecutar
```bash
python -m design_patterns.creational.abstract_factory.example
