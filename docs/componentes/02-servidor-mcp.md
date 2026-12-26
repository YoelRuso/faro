# 2. Servidor MCP

- Diseño aprobado: 2026-12-26
- Cerrado: 2026-12-26
- Código: `ops_mcp/` y `tests/`
- Decisión: [0008](../decisiones/0008-servidor-mcp.md)

## Qué problema resuelve

Cada incidencia tiene unas 20.000 líneas de log. No caben bien en el contexto y costarían mucho. El agente no lee los logs directamente: pregunta mediante herramientas y recibe solo lo útil.

## Cómo funciona

MCP es un protocolo que da herramientas a los agentes de IA. El servidor publica cinco, todas de solo lectura: `list_deployments`, `get_metrics`, `summarize_logs`, `search_logs` y `failure_rate_by`, añadida después de las primeras evals ([decisión 0014](../decisiones/0014-herramienta-de-tasa-de-fallos.md)).

De cada herramienta, el modelo ve el nombre, la descripción y los parámetros con sus tipos. No ve el código.

## Por qué se diseñó así

- **20 líneas como máximo, indicando el total:** `Showing 20 of 2450` le dice al agente que hay más información y que puede afinar la búsqueda.
- **La incidencia se elige al arrancar:** el agente no puede abrir otras ni llegar a `answers/`. Es más seguro quitarle el acceso que pedirle que no mire.

## Cómo puede fallar

- Una mala descripción hace que el modelo use mal una herramienta que funciona bien.
- `search_logs` devuelve las primeras 20 coincidencias. Si lo importante está más adelante, el agente tiene que acotar la búsqueda.
- Los logs son texto que el modelo lee. Si alguien escribe instrucciones en ellos, pueden intentar engañarlo. Se trata en la fase 3.

## Preguntas que me harían en una entrevista

**¿Por qué no parar de buscar al encontrar 20 líneas?**
Porque no sabríamos cuántas hay en total. Se cuentan todas y se recorta al final.

**¿Por qué MCP y no funciones de Python normales?**
Porque es un estándar: el mismo servidor sirve para este agente, para la versión en LangGraph o para Claude Code.
