# 0011. Trazas

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

El informe final no dice dónde se equivocó el agente. Hace falta ver cada paso para corregirlo, para puntuarlo en las evals y para mostrarlo en la web.

## Decisión

- Un archivo JSON propio por investigación, con una línea por suceso: inicio, respuesta del modelo, resultado de herramienta y final.
- Se guardan los resultados completos de las herramientas.
- Las trazas se guardan en `traces/`, fuera de Git. Las que se enseñen en la web se elegirán a mano.
- Lo escribe Claude.

## Alternativas descartadas

- **OpenTelemetry desde el principio:** es el estándar, pero necesita otro programa para ver los datos. Se añadirá en la fase de producción.
- **Guardar solo el tamaño de los resultados:** no se sabría qué vio el agente.

## Consecuencias

El bucle avisa de cada suceso, pero funciona igual si nadie guarda la traza.
