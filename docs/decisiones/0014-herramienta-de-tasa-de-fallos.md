# 0014. Herramienta para comparar la tasa de fallos

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

En `incident-03` el agente acertaba 0 de 5: no decía que también falla el producto 2. Primero se probó a cambiar las instrucciones, en el experimento `check-cases`, con esta frase:

> Before you conclude, check several failing cases, not just one, and compare them with cases that work. Say exactly what is affected.

| | Acierto | Coste medio | Vueltas |
|---|---|---|---|
| `baseline` | 10 de 15 | 0,0043 $ | 4,2 |
| `check-cases` | 10 de 15 | 0,0068 $ | 4,9 |

`incident-03` siguió en 0 de 5 y empeoró: la acción pasó de ser correcta en 5 a serlo en 3. Joel predijo que subirían el coste y las vueltas, y acertó, y que acertaría 4 de 5, y no se cumplió.

Las trazas explican el motivo. Tres de las cinco investigaciones siguieron una sola compra fallida, a pesar de la frase. Las otras dos siguieron dos y tres, todas del producto 4. Siguiendo compras una a una se ven muy pocas de las 905 que fallan.

## Decisión

- Se quita la frase.
- Se añade al servidor MCP la herramienta `failure_rate_by(field, start, end)`: para cada valor de un campo de los logs, cuántas compras hay y cuántas fallan.
- El agente elige el campo. La herramienta no menciona los productos en su descripción, para no hacerla a medida de este examen.
- La escribe Claude.
- **Predicción de Joel, antes de medir:** `incident-03` acertará 4 de 5.

## Alternativas descartadas

- **Insistir con las instrucciones:** pedir que mire más casos no le da los datos que le faltan.
- **Una herramienta de fallos por producto:** resolvería este examen, pero no serviría para otros fallos.

## Consecuencias

El agente tendrá cinco herramientas de lectura. Hay que repetir las tres incidencias para comprobar que no empeoran las otras dos.
