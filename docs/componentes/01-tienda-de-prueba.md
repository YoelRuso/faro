# 1. Tienda de prueba

- Diseño aprobado: 2026-12-26
- Cerrado: 2026-12-26
- Código: `shop/`, `recordings/` y `answers/`
- Decisiones: [0004](../decisiones/0004-sistema-de-prueba.md), [0005](../decisiones/0005-datos-que-registra-la-tienda.md), [0006](../decisiones/0006-como-se-provocan-los-fallos.md) y [0007](../decisiones/0007-grabacion-de-incidencias.md)

## Qué problema resuelve

Es una tienda falsa que simula los servicios y la base de datos. Evita montar una infraestructura real, cuando el objetivo del proyecto es el agente. Además, como los fallos los provocamos nosotros, conocemos la respuesta correcta y podemos medir si el agente acierta.

## Cómo funciona

Cuando un cliente compra, `checkout` pide a `inventory` que reserve el stock. Si lo hay, `inventory` devuelve el importe y `checkout` se lo envía a `payments`, que cobra a través del banco y devuelve el resultado. Todo queda registrado en logs y métricas, y un `request_id` permite seguir una misma compra por todos los servicios.

`lab.py` provoca diez fallos y `record.py` graba cada incidencia. Los siete últimos se añadieron en el componente 9 (decisiones [0016](../decisiones/0016-cuatro-incidencias-nuevas.md) y [0019](../decisiones/0019-tres-incidencias-hasta-diez.md)).

## Por qué se diseñó así

- **Incidencias grabadas:** todas las pruebas usan exactamente las mismas pistas. Si el agente mejora, no es porque la incidencia fuera más fácil esa vez. Grabar no ahorra tokens: eso depende de filtrar los logs.
- **Pistas indirectas:** el despliegue no dice qué cambió y la alerta solo describe el síntoma, para que el agente tenga que investigar.
- **Una pista falsa:** en el fallo del banco hay un despliegue inocente justo antes.

## Cómo puede fallar

- Si falla el cobro, las unidades reservadas no se devuelven al stock.
- Si el banco tarda más de 5 segundos, el cliente ve un error pero le acaban cobrando.
- Solo hay diez incidencias, de una única tienda: acertarlas no demuestra que el agente funcione en cualquier sistema.

## Preguntas que me harían en una entrevista

**¿Qué diferencia hay entre un 502 y un 504?**
Un 504 indica un servicio lento, que no contesta a tiempo. Un 502, un servicio caído o que devuelve un error.

**¿Por qué se agota el pool con 2 conexiones y no con 4?**
Capacidad = conexiones ÷ tiempo por petición. Con 200 ms por reserva, 2 conexiones atienden 10 por segundo y 4 atienden 20. Llegan 15.

**Si hubo un despliegue justo antes del fallo, ¿es el culpable?**
No necesariamente. La hora hace sospechar, pero hay que confirmarlo con las métricas de ese servicio.

**¿Por qué `inventory` muestra cero errores si es el culpable?**
Al principio sí responde bien, pero tarde. Quien se rinde a los 5 segundos es `checkout`.
