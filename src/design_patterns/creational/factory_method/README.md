# Factory Method (Creacional)

## Intención
Definir una interfaz para crear un objeto (Product), pero permitir que las subclases (Creators concretos)
decidan qué clase concreta instanciar.

## Cuándo usarlo
- Cuando el código consumidor debe depender de una abstracción (producto) y no de clases concretas.
- Cuando quieres variar la creación del producto sin cambiar la lógica de negocio que lo usa.
- Cuando necesitas extender “nuevos tipos” sin modificar el código existente (OCP).

## Estructura en este ejemplo
- Product: `Notifier` (Protocol)
- Products concretos: `EmailNotifier`, `SMSNotifier`
- Creator: `NotificationService` (define `create_notifier()` + `notify()`)
- Creators concretos: `EmailNotificationService`, `SMSNotificationService`

## Ejecutar
```bash
python -m design_patterns.creational.factory_method.example
