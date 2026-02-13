# Proxy (Estructural)

## Intencion
Proveer un sustituto o representante de otro objeto para controlar el acceso a este.

## Cuando usarlo
- Cuando quieres carga perezosa (virtual proxy).
- Cuando necesitas agregar control de acceso, cache o logging.

## Estructura en este ejemplo
- Subject: `Image`
- Real Subject: `RealImage`
- Proxy: `CachedImageProxy`

## Ejecutar
```bash
python -m design_patterns.structural.proxy.example
```
