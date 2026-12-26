# 0010. Criterio de las evals

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

En la primera ejecución de `incident-03`, el agente acertó el origen y la acción, pero dijo que solo fallaba el producto 4 cuando también fallaba el 2. Hacía falta decidir si eso es un acierto.

## Decisión

- Se puntúan por separado **culpable**, **causa** y **acción**.
- La investigación es correcta solo si acierta **las tres**.
- La respuesta debe decir con claridad todo lo que se exige. Por eso la causa de `incident-03` menciona ahora los dos productos.

- Cada parte se juzga por sí misma. La acción es correcta si seguirla resuelve toda la avería, aunque la causa esté incompleta.
- La causa debe describir el mismo fallo: un banco lento no es un banco caído.

Con esta regla, aquella ejecución de `incident-03` está mal por la causa.

## Alternativas descartadas

- **Una sola nota, bien o mal:** no dice qué hay que mejorar.
- **Dar por buena una causa incompleta:** puede dejar parte de la avería sin arreglar.

## Consecuencias

El agente empieza con 2 aciertos de 3, con una sola ejecución por incidencia. Hay que repetirlas para que el dato sea fiable.
