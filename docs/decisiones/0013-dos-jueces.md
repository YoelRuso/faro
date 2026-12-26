# 0013. Comparar dos jueces

- Fecha: 2026-12-26
- Estado: aprobada
- Amplía la [decisión 0012](0012-evals.md)

## Contexto

El juez previsto era Claude Haiku 5.5. Joel propuso Jev, un modelo de decisión de TypeSafe que responde a preguntas cerradas con una probabilidad, sin escribir texto.

## Decisión

- Los dos modelos puntúan los mismos informes con los mismos criterios: Claude Haiku 5.5 y `typesafe/jev-1.16`, a través de OpenRouter. La versión de Jev se fija para que los resultados se puedan comparar.
- Se comparan con las notas de Joel. Si empatan, se elige Jev, porque su probabilidad señala los informes dudosos.
- Los informes en los que no coincidan los corrige Joel, para ampliar las notas hechas a mano.
- Joel escribe el juez con Haiku. Claude escribe el de Jev.

## Alternativas descartadas

- **Solo Haiku:** explica sus notas, pero su confianza es poco fiable.
- **Solo Jev:** no explica sus notas, y así cuesta saber si una regla está mal escrita.

## Consecuencias

Hace falta una segunda clave de API, `OPENROUTER_API_KEY`. Seis informes corregidos a mano son pocos para elegir con seguridad.

## Primer resultado de Haiku

Coincidió con Joel en **16 de 18 notas**, incluidas las tres causas mal diagnosticadas. Un juez que aprobase todo habría acertado 15. Los dos desacuerdos eran sobre la acción:

- `incident-03-1`: confundió deshacer la carga del catálogo con volver a una versión anterior de `inventory`. La respuesta era ambigua y se ha aclarado.
- `incident-02-5`: Joel cambió su nota a «no» después de ver el desacuerdo. El informe busca el fallo en la red propia, no en el banco.

Las coincidencias posteriores a estos cambios no sirven para medir al juez, porque ya se conocían sus fallos. Las notas originales están en `experiments/baseline/grades_claude_first.json`.

## Primer resultado de Jev

Coincidió con Joel en **18 de 18 notas**, ya con la respuesta aclarada. En igualdad de condiciones, Haiku también llega a 18, así que es un empate. En los otros 9 informes, los dos jueces dieron las mismas notas.

Jev dudó (probabilidad entre 0,3 y 0,7) en cuatro de esos 9 informes: `incident-02-1`, `incident-02-2`, `incident-02-3` e `incident-03-5`. Joel los corrige a mano, sin ver las notas de los jueces, antes de elegir.

## Resultado con cuatro informes nuevos

Los dos jueces coincidieron con Joel en **10 de 12 notas**, y discreparon en las mismas dos, sobre la causa de `incident-02`:

- `incident-02-1`: Joel cambió su nota a «no» después de ver el desacuerdo. El informe describe un banco caído, no uno lento.
- `incident-02-3`: se queda en «sí». El informe menciona los 30 segundos. Jev dudaba (0,47).

**Se elige Jev**, porque empatan. Haiku se usa cuando haga falta leer el motivo de una nota.

## Defecto encontrado en `incident-02`

Al reiniciar el banco para volverlo lento, el laboratorio dejaba un segundo de errores de conexión. En `incident-02-1` e `incident-02-5`, el agente los tomó por la causa. Se ha corregido: el banco cambia de velocidad sin reiniciarse. La incidencia se ha vuelto a grabar y sus 5 investigaciones se han repetido. Las notas anteriores de `incident-02` corresponden a la grabación antigua, guardada en el commit `9730e54`.
