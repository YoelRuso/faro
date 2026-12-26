# 0006. Cómo se provocan los fallos

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

Con un solo cliente y reservas de 3 ms, un pool de 2 conexiones no se agota y el fallo A no aparece.

## Decisión

- `shop/lab.py` provoca cada fallo y devuelve la tienda a la normalidad.
- Cada reserva ocupa una conexión unos 200 ms y llegan unas 15 compras por segundo. Con 20 conexiones caben unas 100 reservas por segundo; con 2, unas 10.
- La carga del catálogo solo deja escrito `Catalog updated: 5 products`, sin precios.
- Cada incidencia grabada dura 2 minutos sanos y 3 con el fallo.
- El ruido (productos agotados y cantidades no válidas) está siempre presente.

## Alternativas descartadas

- **Registrar los precios nuevos del catálogo:** la respuesta quedaría a la vista. Los logs de `payments` ya muestran el importe negativo.
- **Incidencias más largas:** más realistas, pero más caras de investigar.

## Consecuencias

Hay muchas líneas de log por incidencia. Las tools del agente tendrán que filtrar y limitar lo que devuelven.
