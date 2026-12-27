# 9. Evals ampliadas

- Diseño aprobado: 2026-12-27
- Cerrado: 2026-12-27
- Código: `shop/`, `recordings/`, `answers/`, `evals/` y `experiments/`
- Decisiones: [0015](../decisiones/0015-campos-en-la-descripcion.md), [0016](../decisiones/0016-cuatro-incidencias-nuevas.md), [0017](../decisiones/0017-campos-comparables-y-reconexiones.md), [0018](../decisiones/0018-describir-al-culpable.md), [0019](../decisiones/0019-tres-incidencias-hasta-diez.md) y [0020](../decisiones/0020-a-que-afecta-el-fallo.md)

## Qué problema resuelve

El agente acertaba 15 de 15 con tres incidencias, así que el examen ya no distinguía mejoras. Hacía falta evaluarlo en casos que no conoce, para ver si es consistente o hay que cambiarle algo.

## Cómo funciona

1. La tienda se rompe de siete formas más y se graba cada incidencia. Ya son diez.
2. Joel escribe las respuestas correctas y predice cuántas acertará el agente.
3. Se mide al agente **sin retocarlo**, con cinco repeticiones por incidencia.
4. Solo después se prueba un cambio, y se repiten las diez incidencias.

## Por qué se diseñó así

- **Medir antes de retocar:** guarda una puntuación con la que comparar y permite revertir un cambio que empeore.
- **Incidencias que no se han visto:** cuando ya conocemos la respuesta, atacamos el problema directamente. Acertarlas después no demuestra que el agente sepa generalizar.
- **Repetir todas, no solo la que se quiere arreglar:** un cambio puede mejorar una y empeorar las demás.
- **Dos tandas, de cuatro y de tres:** las tres últimas se eligieron sabiendo dónde fallaba el agente, y sirvieron de prueba limpia para los arreglos anteriores.

## Cómo puede fallar

- **El juez se equivoca en los dos sentidos.** Puede aprobar un informe incompleto o ser demasiado estricto. Por eso la última palabra es de Joel, que corrigió nueve informes de `ten-incidents` y coincidió en 25 de 27 notas.
- **Lo menos comprobado son los aprobados:** de los 42 informes que el juez dio por buenos, Joel solo revisó dos.
- **El laboratorio puede crear pistas falsas.** En la primera grabación de `incident-10` fallaban compras de productos que no estaban bloqueados. Hubo que corregir la tienda y volver a grabar.
- Con cinco repeticiones no se ven diferencias pequeñas.
- `incident-10` es el punto débil conocido: el agente no siempre dice que el fallo solo afecta a un producto.

## Resultados

| Experimento | Cambio | Aciertos según el juez |
|---|---|---|
| `seven-incidents` | Ninguno: primera medición con las cuatro nuevas | 25 de 35 |
| `comparable-fields` | Solo se ofrecen campos comparables | 28 de 35; 30 tras corregir la respuesta de `incident-06` |
| `culprit-component` | Se describe mejor al culpable | 31 de 35 |
| `ten-incidents` | Ninguno: primera medición con las tres últimas | 42 de 50 |
| `affected-purchases` | La causa dice a qué compras afecta. Descartado | 35 de 50 |

En las tres últimas incidencias, medidas sin retocar al agente, acierta 11 de 15.

## Preguntas que me harían en una entrevista

**Si un cambio mejora el caso que querías arreglar, ¿lo dejas?**
No sin medir los demás. Un cambio subió `incident-10` de 2 a 3 aciertos, pero el total bajó de 42 a 35. Midiendo solo esa, nos habríamos quedado con un agente peor.

**¿Por qué no basta con acertar 15 de 15?**
Porque eran incidencias que ya conocíamos, y una herramienta se diseñó después de ver fallar una de ellas.

**¿Quién decide si un informe es correcto?**
El juez puntúa los 50, pero el criterio es mío. Lo compruebo corrigiendo informes a mano.
