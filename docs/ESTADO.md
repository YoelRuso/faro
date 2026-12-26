# Estado del proyecto

Última actualización: 2026-12-26

## Dónde estamos

Repositorio y reglas de trabajo creados. Aprobados Python, el harness a mano y la comparación posterior con LangGraph ([decisión 0002](decisiones/0002-python-harness-a-mano-y-langgraph.md)). Modelo elegido: Claude Haiku 5.5 ([decisión 0003](decisiones/0003-modelo-claude-haiku-5-5.md)). Componente 1 cerrado: la tienda de prueba, tres fallos, tres incidencias grabadas y sus respuestas. Componente 2 cerrado: el servidor MCP. Componente 3 cerrado: el bucle del agente, que ya ha investigado las tres incidencias con el modelo real. Componente 5 cerrado: las trazas. Componente 6 cerrado: las evals.

## Siguiente paso

Primer experimento de mejora: arreglar `incident-03`, que falla 5 de 5 veces porque el agente no dice que también falla el producto 2. Los resultados de partida están en la [nota de las evals](componentes/06-evals.md).

- **Joel elige** cambiar primero las instrucciones, para que el agente compruebe varios casos antes de concluir. Frase aprobada: «Before you conclude, check several failing cases, not just one, and compare them with cases that work. Say exactly what is affected.» Experimento: `check-cases`.
- **Predicción de Joel, antes de medir:** subirán el coste y las vueltas, y `incident-03` acertará 4 de 5.
- Si no funciona, la alternativa es una herramienta que cuente los fallos por producto.

Otro problema visto en las trazas: en 3 de las 5 investigaciones de `incident-02`, el agente pidió métricas desde las `20:90`, una hora que no existe. Se recupera, pero gasta una llamada.

La gestión del contexto (4) se deja para cuando los datos digan que hace falta: las investigaciones actuales duran entre 3 y 5 vueltas.

Experimento para las evals: las instrucciones del agente empiezan cortas. Medir si mejora al añadir consejos como «lo que ocurre justo antes del fallo es sospechoso, no culpable».

El resto de decisiones pendientes se toma cuando haga falta.

## Decisiones pendientes

Son propuestas de Claude. Ninguna está aprobada.

| Decisión | Propuesta |
|---|---|
| Modelo de referencia | Opus 5.6 en muy pocas ejecuciones, al final y si queda saldo |
| Web | TypeScript y React, con pnpm |
| Base de datos vectorial | PostgreSQL con pgvector |
| Nube | AWS con Terraform |
| Demo pública | Sesiones grabadas; agente en vivo con acceso y presupuesto limitados |

## Componentes

Estados: pendiente → en diseño → aprobado → en construcción → por explicar → cerrado.

El orden, las fases y el alcance también son una propuesta.

| # | Componente | Fase | Escribe | Estado |
|---|---|---|---|---|
| 1 | Sistema de prueba al que provocarle fallos | 1 | Claude | [cerrado](componentes/01-tienda-de-prueba.md) |
| 2 | Servidor MCP de solo lectura (logs, métricas, despliegues) | 1 | Joel (`search_logs`, corregido por Claude) y Claude | [cerrado](componentes/02-servidor-mcp.md) |
| 3 | Bucle del agente y límites de pasos y coste | 1 | Joel, con correcciones de Claude | [cerrado](componentes/03-bucle-del-agente.md) |
| 4 | Gestión del contexto | 1 | por decidir | aplazado |
| 5 | Trazas | 1 | Claude | [cerrado](componentes/05-trazas.md) |
| 6 | Evals con los 3 primeros fallos | 1 | Joel, con correcciones de Claude, y Claude | [cerrado](componentes/06-evals.md) |
| 7 | RAG: ingesta de runbooks | 2 | por decidir | pendiente |
| 8 | RAG: búsqueda y citas | 2 | Joel | pendiente |
| 9 | Evals ampliadas (unos 10 escenarios) y comparativas | 2 | Joel | pendiente |
| 10 | Versión en LangGraph y comparación con el harness propio | 2 | por decidir | pendiente |
| 11 | Permisos y aprobación humana del rollback | 3 | Joel | pendiente |
| 12 | Defensa ante prompt injection | 3 | Joel | pendiente |
| 13 | Web de incidencias, trazas y aprobaciones | 4 | Claude | pendiente |
| 14 | Infraestructura en AWS y CI/CD | 4 | Claude | pendiente |
