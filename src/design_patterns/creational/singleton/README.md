# Singleton (Creational)

## Intencion
Garantizar que una clase tenga una unica instancia y proporcionar un punto global de acceso a ella.

## Cuando usarlo
- Cuando necesitas compartir un estado unico de la aplicacion (por ejemplo, configuracion).
- Cuando crear multiples instancias causaria inconsistencias.
- Cuando quieres inicializacion perezosa (lazy) de una unica instancia.

## Estructura en este ejemplo
- Singleton: `AppConfig` (controla su unica instancia en `__new__`)
- Cliente: consume la instancia via `AppConfig(...)` o `get_config()`

## Ejecutar
```bash
python -m design_patterns.creational.singleton.example
```
