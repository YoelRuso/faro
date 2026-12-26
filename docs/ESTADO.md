# Estado del proyecto

Última actualización: 2026-12-26

## Dónde estamos

Repositorio y reglas de trabajo creados. Aprobados Python, el harness a mano y la comparación posterior con LangGraph ([decisión 0002](decisiones/0002-python-harness-a-mano-y-langgraph.md)). Modelo elegido: Claude Haiku 5.5 ([decisión 0003](decisiones/0003-modelo-claude-haiku-5-5.md)). Componente 1 cerrado: la tienda de prueba, tres fallos, tres incidencias grabadas y sus respuestas. Componente 2 cerrado: el servidor MCP. Componente 3 cerrado: el bucle del agente, que ya ha investigado las tres incidencias con el modelo real.

## Siguiente paso

Componente 6, evals ([decisión 0012](decisiones/0012-evals.md)). El experimento `baseline` ya está ejecutado: 15 investigaciones en `experiments/baseline/`. Faltan:

1. Joel corrige 6 informes a mano: **hecho** (`experiments/baseline/hand_grades.json`, con tres notas revisadas después de comentarlas con Claude, antes de ejecutar el juez).
2. Instrucciones del juez: empezadas por Joel y completadas por Claude con su criterio, **aprobadas**.
3. Dos jueces ([decisión 0013](decisiones/0013-dos-jueces.md)): **hecho**. Se elige Jev. `incident-02` se ha vuelto a grabar sin el defecto del laboratorio.
4. Resultados (`python -m evals.results baseline`): **hecho**. `is_success` y `summarize` los planteó Joel con una plantilla y los completó Claude.
5. Comparar las notas del juez con las de Joel: **hecho**.

Falta que Joel explique el componente para cerrarlo. Resultado del experimento `baseline`:

| Incidencia | Acierto | Coste medio | Vueltas |
|---|---|---|---|
| `incident-01` | 5 de 5 | 0,0031 $ | 3,4 |
| `incident-02` | 5 de 5 | 0,0055 $ | 4,8 |
| `incident-03` | 0 de 5 | 0,0042 $ | 4,4 |
| Total | 10 de 15 | 0,0043 $ | 4,2 |

En `incident-03` falla siempre la causa, y una vez también el culpable. La acción es correcta en las cinco.

Primer problema que medir: en `incident-03` el agente solo señala el producto 4 (2 de 2 ejecuciones). Posibles arreglos, sin tocar nada hasta tener evals: pedirle que compruebe más casos o darle una herramienta que cuente los fallos por producto.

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
| 6 | Evals con los 3 primeros fallos | 1 | Joel | en construcción |
| 7 | RAG: ingesta de runbooks | 2 | por decidir | pendiente |
| 8 | RAG: búsqueda y citas | 2 | Joel | pendiente |
| 9 | Evals ampliadas (unos 10 escenarios) y comparativas | 2 | Joel | pendiente |
| 10 | Versión en LangGraph y comparación con el harness propio | 2 | por decidir | pendiente |
| 11 | Permisos y aprobación humana del rollback | 3 | Joel | pendiente |
| 12 | Defensa ante prompt injection | 3 | Joel | pendiente |
| 13 | Web de incidencias, trazas y aprobaciones | 4 | Claude | pendiente |
| 14 | Infraestructura en AWS y CI/CD | 4 | Claude | pendiente |
