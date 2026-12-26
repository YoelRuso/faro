# Estado del proyecto

Última actualización: 2026-12-26

## Dónde estamos

Repositorio y reglas de trabajo creados. Todavía no hay código.

## Siguiente paso

Decidir la base técnica (primera tabla) y después empezar el ciclo del componente 1.

## Decisiones pendientes

Son propuestas de Claude. Ninguna está aprobada.

| Decisión | Propuesta |
|---|---|
| Lenguaje | TypeScript en un monorepo con pnpm |
| Framework de agentes | Ninguno: harness a mano con el SDK del modelo y el SDK oficial de MCP |
| Proveedor y modelo | Por decidir |
| Base de datos vectorial | PostgreSQL con pgvector |
| Nube | AWS con Terraform |
| Demo pública | Sesiones grabadas; agente en vivo con acceso y presupuesto limitados |

## Componentes

Estados: pendiente → en diseño → aprobado → en construcción → por explicar → cerrado.

El orden, las fases y el alcance también son una propuesta.

| # | Componente | Fase | Escribe | Estado |
|---|---|---|---|---|
| 1 | Sistema de prueba al que provocarle fallos | 1 | Claude | pendiente |
| 2 | Servidor MCP de solo lectura (logs, métricas, despliegues) | 1 | por decidir | pendiente |
| 3 | Bucle del agente y límites de pasos y coste | 1 | Joel | pendiente |
| 4 | Gestión del contexto | 1 | por decidir | pendiente |
| 5 | Trazas | 1 | por decidir | pendiente |
| 6 | Evals con los 3 primeros fallos | 1 | Joel | pendiente |
| 7 | RAG: ingesta de runbooks | 2 | por decidir | pendiente |
| 8 | RAG: búsqueda y citas | 2 | Joel | pendiente |
| 9 | Evals ampliadas (unos 10 escenarios) y comparativas | 2 | Joel | pendiente |
| 10 | Permisos y aprobación humana del rollback | 3 | Joel | pendiente |
| 11 | Defensa ante prompt injection | 3 | Joel | pendiente |
| 12 | Web de incidencias, trazas y aprobaciones | 4 | Claude | pendiente |
| 13 | Infraestructura en AWS y CI/CD | 4 | Claude | pendiente |
