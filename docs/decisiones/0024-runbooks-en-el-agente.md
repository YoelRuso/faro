# 0024. Cómo usa el agente los runbooks

- Fecha: 2026-12-27
- Estado: aprobada. Construida, sin medir todavía

## Contexto

La búsqueda encuentra el runbook correcto ([decisión 0023](0023-busqueda-por-palabras.md)), pero casi siempre devuelve algo: en las tres incidencias sin runbook, devuelve trampas.

## Decisión

- **Herramienta `search_runbooks(query)`** en el servidor MCP. Devuelve hasta 3 documentos enteros, con su nombre.
- **Campo `runbook` en el informe:** el nombre de la guía seguida, o `none`. Va antes de la acción, porque el modelo escribe los campos en ese orden.
- **Instrucciones:** antes de recomendar, buscar en los runbooks; seguir uno solo si sus síntomas coinciden; si dos se contradicen, el más reciente; si ninguno encaja, decirlo.
- **La cita se comprueba con código**, en `evals.citations`, sin juez. `expected_runbooks.json` dice qué nombres valen. `roll-back-a-service` se acepta en `incident-01`, `04`, `05` y `08`.
- **Se comparan tres versiones** con las diez incidencias: sin runbooks (`ten-incidents`), con la búsqueda y con los 56 documentos vigentes en las instrucciones (`FARO_RUNBOOKS=all`).
- Joel decide, antes de medir, qué dato de la empresa tiene que aparecer en la acción de cada incidencia con runbook. Sin eso, solo se sabría que el agente citó la guía, no que la siguió.

## Consecuencias

- Cambiar el informe ya empeoró al agente una vez ([decisión 0020](0020-a-que-afecta-el-fallo.md)). Por eso se repiten las diez incidencias.
- Los 56 documentos ocupan unos 16.000 tokens en cada llamada, medidos en una prueba. Se habían estimado 13.000 para los 60.
- Si algo mejora, puede ser porque los runbooks dan parte del diagnóstico.
