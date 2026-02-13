# Adapter (Estructural)

## Intención
Convertir la interfaz de una clase existente (Adaptee) en otra interfaz que el cliente espera (Target).

## Cuándo usarlo
- Integración con librerías/servicios legacy o de terceros con APIs incompatibles.
- Evitar modificar el código cliente existente.

## Estructura en este ejemplo
- Target: `PaymentGateway`
- Adaptee: `LegacyBankAPI` (`make_payment(user, amount, currency)`)
- Adapter: `LegacyBankAdapter` (convierte centavos -> unidades y agrega currency)
- Client: `checkout()`

## Ejecutar
```bash
python -m design_patterns.structural.adapter.example
