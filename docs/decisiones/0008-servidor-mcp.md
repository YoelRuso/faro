# 0008. Servidor MCP

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

Cada incidencia tiene unas 20.000 líneas de log. El agente no puede leerlas todas y necesita herramientas para preguntar.

## Decisión

Un servidor MCP de solo lectura en `ops_mcp/`, con el SDK oficial de Python y cuatro herramientas:

- `list_deployments`: qué cambió y cuándo.
- `get_metrics`: errores, tiempos de respuesta y cola de un servicio.
- `summarize_logs`: agrupa los mensajes repetidos.
- `search_logs`: filtra por servicio, nivel, texto, `request_id` y horas.

Además:

- `search_logs` devuelve 20 líneas como máximo e indica cuántas hay en total.
- La incidencia se elige al arrancar el servidor. El agente no puede abrir otras ni acceder a `answers/`.

## Alternativas descartadas

- **Búsquedas sin límite:** una sola podría llenar el contexto y gastar el saldo.
- **Escribir el protocolo a mano:** mucho trabajo que no demuestra nada sobre el agente.

## Consecuencias

El modelo elige las herramientas solo por su nombre, descripción y parámetros, así que una mala descripción es un error como cualquier otro.
