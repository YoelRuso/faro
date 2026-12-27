# 0015. Enumerar los campos en la descripción de `failure_rate_by`

- Fecha: 2026-12-27
- Estado: aprobada, corregida por la [decisión 0017](0017-campos-comparables-y-reconexiones.md)

## Contexto

En el experimento `failure-rate`, 9 de las 17 llamadas a `failure_rate_by` pidieron un campo que no existe (`product`, `version`, `sku`...), en 8 de las 15 investigaciones. La descripción decía que el campo era «uno visto en los logs», y el agente llamaba a la herramienta antes de haber visto ninguno. Se corregía con el mensaje de error, pero gastaba una llamada.

## Decisión

La descripción enumera los campos disponibles. Se calculan a partir de los logs de cada incidencia al arrancar el servidor.

## Alternativas descartadas

- **Escribir los campos a mano:** dejaría de ser cierto en cuanto cambiaran los logs. `amount_cents`, por ejemplo, solo aparece en `incident-03`.
- **Dejarlo como estaba:** el agente se recupera solo, pero pierde una llamada en la mitad de las investigaciones.

## Consecuencias

- El modelo ve ahora `product_id` en la descripción. La [decisión 0014](0014-herramienta-de-tasa-de-fallos.md) evitaba mencionar los productos para no hacer la herramienta a medida del examen. Sigue sin estar a medida, porque la lista sale de los logs, pero da más pistas que antes.
- `amount_cents` solo se registra al rechazar un cobro, así que verlo en la lista ya es un indicio.
- Los resultados de `failure-rate` son de la descripción anterior. Falta un experimento nuevo para saber si desaparecen las llamadas fallidas y si el acierto se mantiene.
