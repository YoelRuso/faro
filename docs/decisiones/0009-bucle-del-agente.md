# 0009. Bucle del agente

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

El bucle es la pieza central del harness: envía el historial al modelo, ejecuta las herramientas que pide y decide cuándo parar.

## Decisión

- Bucle propio en Python con el SDK de Anthropic, sin su bucle automático (*tool runner*).
- Las herramientas llegan del servidor MCP.
- Si una herramienta falla, el error vuelve al modelo para que pueda corregirse.
- El informe final tiene los mismos campos que las respuestas correctas: culpable, causa, pruebas y acción.
- Límites por investigación: **15 vueltas y 0,05 $**.
- Al llegar a un límite, la investigación se para y se marca como incompleta.
- Joel escribe el bucle en trozos pequeños. Claude escribe la conexión MCP, el cálculo del coste, los tests con un modelo falso y el comando para lanzarlo.

## Alternativas descartadas

- **El *tool runner* del SDK:** menos código, pero oculta lo que el proyecto quiere demostrar.
- **Pedir una conclusión al llegar al límite:** más útil en una guardia real, pero puede inventarse una causa. Se podrá añadir y medir más adelante.

## Consecuencias

Cada vuelta envía el historial completo, así que cuesta más que la anterior. La gestión del contexto es el componente 4.
