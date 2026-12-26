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
