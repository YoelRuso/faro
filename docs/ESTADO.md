# Estado del proyecto

Última actualización: 2026-12-26

## Dónde estamos

Repositorio y reglas de trabajo creados. Aprobados Python, el harness a mano y la comparación posterior con LangGraph ([decisión 0002](decisiones/0002-python-harness-a-mano-y-langgraph.md)). Modelo elegido: Claude Haiku 5.5 ([decisión 0003](decisiones/0003-modelo-claude-haiku-5-5.md)). Diseño del sistema de prueba aprobado ([decisión 0004](decisiones/0004-sistema-de-prueba.md)) y paso 1 aprobado: la tienda funciona en `shop/`.

## Siguiente paso

Joel explica el componente 1 con sus palabras. Si no quedan huecos, se cierra y se escribe su nota en `docs/componentes/`. Después, componente 2: servidor MCP. Pasos del componente 1:

1. Servicios funcionando, sin fallos: **aprobado**.
2. Logs, métricas y despliegues ([decisión 0005](decisiones/0005-datos-que-registra-la-tienda.md)): **aprobado**.
3. Los tres fallos y el ruido ([decisión 0006](decisiones/0006-como-se-provocan-los-fallos.md)): **aprobado**.
4. Grabación de incidencias ([decisión 0007](decisiones/0007-grabacion-de-incidencias.md)): **aprobado**.

Para repasar al cerrar el componente: qué pasa cuando se agota el pool, la diferencia entre 502 y 504, qué métrica señala a la base de datos y cuál solo indica lentitud, cómo se calcula la capacidad (conexiones ÷ tiempo por petición; ¿bastarían 4 para 15 compras por segundo?) y por qué la hora de un despliegue no basta para culparlo.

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
| 1 | Sistema de prueba al que provocarle fallos | 1 | Claude | por explicar |
| 2 | Servidor MCP de solo lectura (logs, métricas, despliegues) | 1 | por decidir | pendiente |
| 3 | Bucle del agente y límites de pasos y coste | 1 | Joel | pendiente |
| 4 | Gestión del contexto | 1 | por decidir | pendiente |
| 5 | Trazas | 1 | por decidir | pendiente |
| 6 | Evals con los 3 primeros fallos | 1 | Joel | pendiente |
| 7 | RAG: ingesta de runbooks | 2 | por decidir | pendiente |
| 8 | RAG: búsqueda y citas | 2 | Joel | pendiente |
| 9 | Evals ampliadas (unos 10 escenarios) y comparativas | 2 | Joel | pendiente |
| 10 | Versión en LangGraph y comparación con el harness propio | 2 | por decidir | pendiente |
| 11 | Permisos y aprobación humana del rollback | 3 | Joel | pendiente |
| 12 | Defensa ante prompt injection | 3 | Joel | pendiente |
| 13 | Web de incidencias, trazas y aprobaciones | 4 | Claude | pendiente |
| 14 | Infraestructura en AWS y CI/CD | 4 | Claude | pendiente |
