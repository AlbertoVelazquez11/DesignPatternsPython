# Facade (Estructural)

## Intencion
Proveer una interfaz simple y unificada para un subsistema complejo.

## Cuando usarlo
- Cuando un cliente necesita usar un flujo complejo sin conocer detalles internos.
- Cuando quieres reducir acoplamiento entre cliente y subsistema.

## Estructura en este ejemplo
- Subsystems: `VideoReader`, `CodecDetector`, `VideoEncoder`, `VideoWriter`
- Facade: `VideoConverterFacade`

## Ejecutar
```bash
python -m design_patterns.structural.facade.example
```
