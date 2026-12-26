# 0007. Grabación de incidencias

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

Las evals necesitan que todas las ejecuciones investiguen exactamente la misma incidencia.

## Decisión

- `shop/record.py` arranca una tienda limpia, provoca un fallo y guarda lo que registra.
- Las grabaciones se guardan comprimidas en Git, en `recordings/`. Ocupan unos 220 KB cada una.
- Sus nombres son neutros (`incident-01`) para no delatar el fallo.
- La alerta solo describe el síntoma. Salta tras dos resúmenes seguidos de `checkout` con más de un 20 % de errores.
- Las respuestas correctas, escritas por Joel, están en `answers/`. El agente no debe tener acceso a esa carpeta.
- Solo se exige al agente lo que puede ver en los logs, las métricas o los despliegues.

## Alternativas descartadas

- **Grabar en cada equipo:** las grabaciones saldrían distintas y los resultados no serían comparables.
- **Alerta con una pista de dónde mirar:** menos realista y demasiado fácil.

## Consecuencias

- Cada incidencia tiene unas 20.000 líneas de log, demasiadas para leerlas enteras. El agente tendrá que buscar y filtrar.
- Los despliegues iniciales se mueven a tres días antes. Es un retoque: ocurren al arrancar la tienda y, sin él, todos los servicios parecerían recién desplegados.
- Si cambian los servicios o sus logs, hay que volver a grabar.
