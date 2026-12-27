# 0024. Cómo usa el agente los runbooks

- Fecha: 2026-12-27
- Estado: aprobada y medida, según el juez y sin corregir a mano

## Contexto

La búsqueda encuentra el runbook correcto ([decisión 0023](0023-busqueda-por-palabras.md)), pero casi siempre devuelve algo: en las tres incidencias sin runbook, devuelve trampas.

## Decisión

- **Herramienta `search_runbooks(query)`** en el servidor MCP. Devuelve hasta 3 documentos enteros, con su nombre.
- **Campo `runbook` en el informe:** el nombre de la guía seguida, o `none`. Va antes de la acción, porque el modelo escribe los campos en ese orden.
- **Instrucciones:** antes de recomendar, buscar en los runbooks; seguir uno solo si sus síntomas coinciden; si dos se contradicen, el más reciente; si ninguno encaja, decirlo.
- **La cita se comprueba con código**, en `evals.citations`, sin juez. `expected_runbooks.json` dice qué nombres valen. `roll-back-a-service` se acepta en `incident-01`, `04`, `05` y `08`.
- **Se comparan tres versiones** con las diez incidencias: sin runbooks (`ten-incidents`), con la búsqueda y con los 56 documentos vigentes en las instrucciones (`FARO_RUNBOOKS=all`).
- Joel decide, antes de medir, qué dato de la empresa tiene que aparecer en la acción de cada incidencia con runbook. Sin eso, solo se sabría que el agente citó la guía, no que la siguió.
- El dato está en `runbook_fact`, dentro de `answers/`. Joel eligió entre dos opciones por incidencia y se quedó con las que recomendó Claude.
- **Predicción de Joel, antes de medir:** 50 de 50 citas correctas. No distinguió entre las dos versiones ni dijo cuál acertaría más.

## Consecuencias

- Cambiar el informe ya empeoró al agente una vez ([decisión 0020](0020-a-que-afecta-el-fallo.md)). Por eso se repiten las diez incidencias.
- Los 56 documentos ocupan unos 16.000 tokens en cada llamada, medidos en una prueba. Se habían estimado 13.000 para los 60.
- Si algo mejora, puede ser porque los runbooks dan parte del diagnóstico.

## Resultado

| Versión | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | Diagnóstico | Cita correcta | Dato del runbook | Coste medio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ten-incidents`, sin runbooks | 5 | 4 | 3 | 5 | 5 | 4 | 5 | 5 | 4 | 2 | 42 de 50 | | 5 de 35 | 0,0039 $ |
| `with-search` | 5 | 5 | 5 | **0** | 5 | 5 | 5 | 5 | 5 | 5 | 45 de 50 | 50 de 50 | 35 de 35 | 0,0043 $ |
| `all-runbooks` | 5 | 5 | **0** | **0** | 5 | 5 | 5 | 4 | 5 | 5 | 39 de 50 | 50 de 50 | 35 de 35 | 0,0077 $ |

- **El dato de la empresa pasa de 5 a 35 de 35.** Es la mejora clara. Los 5 de antes eran de `incident-02` e `incident-07`, donde el agente puede deducirlo en parte.
- **La predicción de Joel, 50 de 50 citas, se cumple** en las dos versiones. En las tres incidencias sin runbook, el agente dice que no hay ninguno o cita la guía general de revertir.
- **La búsqueda gasta un 44 % menos que dar todos los documentos**, y no acierta menos.
- **`incident-04` pasa de 5 a 0, pero la nota exagera el cambio.** La respuesta correcta es que se rechazan los importes altos, y casi ningún informe lo ha dicho nunca, tampoco sin runbooks. Antes decían qué compras fallaban («sobre todo el producto 3», «pedidos de varias unidades») y el juez lo aceptaba. Ahora suelen decir que rechaza «importes enteros válidos», el detalle con el que se descarta la trampa `charge-rejected-decimals`. El informe pierde información, pero el diagnóstico ya estaba incompleto antes. Ver el criterio de abajo.
- **`incident-03` pasa de 3 a 0 con todos los documentos.** La causa es correcta en cuatro de los cinco informes; falla la acción, que pide confirmar los precios en vez de corregirlos.

## Criterio para la causa de `incident-04`

Joel decide, después de ver estos resultados y por recomendación de Claude, que la causa tiene que decir que se rechazan los importes **altos**. Es coherente con `incident-10`, donde exigió nombrar el producto 1.

Claude lo aplicó a los quince informes de las tres versiones, y ninguno lo cumple. Las notas del juez no se han cambiado, pero la comparación queda así:

| Versión | Según el juez | Con el criterio de Joel en la 04 |
|---|---|---|
| `ten-incidents`, sin runbooks | 42 de 50 | 37 de 50 |
| `with-search` | 45 de 50 | 45 de 50 |
| `all-runbooks` | 39 de 50 | 39 de 50 |

- Los runbooks no empeoran el resultado de `incident-04`: estaba mal antes y sigue mal. Es un punto débil conocido, y no se toca al agente por esto.
- Los experimentos anteriores a este también incluyen aciertos de `incident-04` que con este criterio no lo serían.

## Límites de este resultado

- La diferencia en el diagnóstico, 37 o 42 frente a 45, no es concluyente con cinco repeticiones.
- Los runbooks, sus trampas y las incidencias se escribieron para este proyecto, y los correctos citan los errores literales. Unas citas perfectas aquí no garantizan lo mismo con documentación real.
- `incident-10` mejora de 2 a 5, pero su runbook dice que solo falla un producto: parte del diagnóstico viene dado.
