# 0017. Campos comparables y registro de reconexiones

- Fecha: 2026-12-27
- Estado: aprobada

## Contexto

El experimento `seven-incidents` midió la descripción con campos ([decisión 0015](0015-campos-en-la-descripcion.md)) y las cuatro incidencias nuevas ([decisión 0016](0016-cuatro-incidencias-nuevas.md)). Aparecieron dos problemas:

- **`incident-03` bajó de 5 a 1 de 5.** Al ver `amount_cents` en la lista, el agente lo pidió en las cinco investigaciones. Es un campo engañoso: solo se registra al rechazar un cobro, así que siempre sale un 100 % de fallos. En dos ya no miró `product_id` y culpó a `checkout`.
- **`incident-06` acertó 1 de 5, pero el examen estaba incompleto.** Ningún log decía que la base de datos siguiera caída, así que no se podía descartar que se hubiera reiniciado.

## Decisión

- `failure_rate_by` solo ofrece los campos que aparecen en alguna compra que no falló.
- `inventory` registra cada intento fallido de reconexión: `Could not connect to the database`. Solo cambia `incident-06`, que se vuelve a grabar. La grabación anterior está en el commit `299867b`.

## Resultado

Aciertos según el juez, sin corregir aún a mano:

| Experimento | 01 | 02 | 03 | 04 | 05 | 06 | 07 | Total | Coste medio |
|---|---|---|---|---|---|---|---|---|---|
| `failure-rate` | 5 | 5 | 5 | | | | | 15 de 15 | 0,0049 $ |
| `seven-incidents` | 5 | 5 | 1 | 3 | 5 | 1 | 5 | 25 de 35 | 0,0036 $ |
| `comparable-fields` | 5 | 4 | 5 | 5 | 5 | 0 | 4 | 28 de 35 | 0,0039 $ |

- Las llamadas a `failure_rate_by` con un campo que no existe pasaron de 9 a 0 en los dos experimentos nuevos.
- Los fallos de 02 y 07 son uno en cada una, en la acción y con el juez dudando.

## Límites de este resultado

- La predicción de Joel (3, 5, 4 y 5) se compara con `seven-incidents`, la primera medición: 3, 5, 1 y 5.
- El arreglo se diseñó después de ver fallar `incident-03`. `incident-03` e `incident-04` ya no son una prueba limpia de él.
- La nueva `incident-06` ganó los intentos de reconexión, pero perdió una pista: el error ya no menciona el cierre de PostgreSQL, solo `server closed the connection unexpectedly`. Se ve que la base de datos no responde, pero no que se haya apagado, y la respuesta correcta dice las dos cosas. Está pendiente de revisar.
