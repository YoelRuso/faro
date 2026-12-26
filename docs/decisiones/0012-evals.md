# 0012. Evals

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

Con una sola ejecución no se puede saber si un cambio mejora o empeora al agente. Además, el agente nunca escribe la causa con las mismas palabras que la respuesta correcta.

## Decisión

- Cada incidencia se repite **5 veces**: 15 investigaciones por experimento.
- Un modelo juez, **Claude Haiku 5.5**, compara cada informe con la respuesta de Joel, según el criterio de la [decisión 0010](0010-criterio-de-las-evals.md).
- Joel corrige **6 informes a mano**, dos por incidencia, sin ver la nota del juez. Si no coinciden, se mejoran las instrucciones del juez o se cambia de modelo.
- Primero se guardan las investigaciones y después se puntúan. Así se puede corregir al juez sin volver a pagar al agente.
- Joel decide el criterio y escribe la función que puntúa y el cálculo de resultados. Las instrucciones del juez las empezó Joel y las completó Claude con ese criterio, a petición suya. Claude escribe el resto.

## Alternativas descartadas

- **Palabras clave:** gratis, pero frágil. «No es inventory» contiene «inventory».
- **Corregir todo a mano:** lo más fiable, pero no es viable repetirlo en cada cambio.

## Consecuencias

Cinco repeticiones bastan para ver fallos claros, no diferencias pequeñas.
