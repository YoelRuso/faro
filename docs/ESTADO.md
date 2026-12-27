# Estado del proyecto

Última actualización: 2026-12-27

## Dónde estamos

Repositorio y reglas de trabajo creados. Aprobados Python, el harness a mano y la comparación posterior con LangGraph ([decisión 0002](decisiones/0002-python-harness-a-mano-y-langgraph.md)). Modelo elegido: Claude Haiku 5.5 ([decisión 0003](decisiones/0003-modelo-claude-haiku-5-5.md)). Componente 1 cerrado: la tienda de prueba, tres fallos, tres incidencias grabadas y sus respuestas. Componente 2 cerrado: el servidor MCP. Componente 3 cerrado: el bucle del agente, que ya ha investigado las tres incidencias con el modelo real. Componente 5 cerrado: las trazas. Componente 6 cerrado: las evals. Componente 9 cerrado: las evals ampliadas a diez incidencias.

## Siguiente paso

**Fase 1 terminada.** El agente acierta 15 de 15 investigaciones, frente a 10 de 15 al empezar. Se probó a cambiar las instrucciones, que no funcionó, y a añadir la herramienta `failure_rate_by`, que sí ([decisión 0014](decisiones/0014-herramienta-de-tasa-de-fallos.md)).

**Joel decidió parar aquí el desarrollo el 2026-12-26.** La presentación en el portfolio está terminada:

1. Rehacer el README: **hecho**.
2. Página estática que reproduzca `incident-03` con las trazas guardadas: **hecha** y publicada como caso de Faro, en [español](https://joelmorera.dev/proyectos/faro/) y en [inglés](https://joelmorera.dev/en/projects/faro/).
3. Repasar `CLAUDE.md` y elegir licencia: **hecho**, MIT.
4. Hacer público el repositorio: **hecho**.

**Joel retoma el desarrollo (2026-12-27) por el componente 9**, antes que el 7, porque el examen ya no distinguía mejoras. Cuatro incidencias nuevas aprobadas ([decisión 0016](decisiones/0016-cuatro-incidencias-nuevas.md)):

1. Fallos en `lab.py`, grabaciones y evals adaptadas a siete incidencias: **hecho**.
2. Joel escribe `answers/incident-04.json` a `incident-07.json`: **hecho**, con correcciones, pruebas propuestas y traducción de Claude.
3. Joel anota su predicción en la decisión 0016, antes de medir: **hecho**.
4. Medir al agente tal como está, sin retocarlo: **hecho**, experimento `seven-incidents`, 25 de 35 según el juez. Tras dos arreglos ([decisión 0017](decisiones/0017-campos-comparables-y-reconexiones.md)), `comparable-fields` acierta 28 de 35. Tras describir mejor al culpable ([decisión 0018](decisiones/0018-describir-al-culpable.md)), `culprit-component` acierta 31 de 35, e `incident-06`, 4 de 5.
5. Joel corrige informes a mano para comprobar al juez con los fallos nuevos: hechos los cinco de `incident-06` en `comparable-fields`. Joel decide no corregir los de `culprit-component` y fija el criterio para el culpable.
6. Tres incidencias más, hasta diez, como prueba limpia de los arreglos ([decisión 0019](decisiones/0019-tres-incidencias-hasta-diez.md)):
   - Fallos en `lab.py`, grabaciones y evals adaptadas a diez incidencias: **hecho**.
   - Joel escribe `answers/incident-08.json` a `incident-10.json` y anota su predicción en la decisión 0019: **hecho**, con correcciones y traducción de Claude.
   - Medir al agente sin retocarlo: **hecho**, experimento `ten-incidents`, 42 de 50 según el juez y 11 de 15 en las tres nuevas, lo mismo que predijo Joel en total. `incident-10` acierta 2 de 5.
   - Joel corrige informes a mano para comprobar al juez: **hecho**, nueve informes y 25 de 27 notas iguales. Con sus correcciones son 44 de 50.
   - Un único intento de mejorar `incident-10`: la causa del informe dice a qué compras afecta ([decisión 0020](decisiones/0020-a-que-afecta-el-fallo.md)). Medido en `affected-purchases`: empeora, de 42 a 35 de 50 según el juez, e `incident-10` solo pasa de 2 a 3 de 5. Cambio descartado.

**Componente 9 cerrado el 2026-12-27.** El agente acierta 42 de 50 según el juez, 44 con las correcciones de Joel. Punto débil conocido: `incident-10`, 2 de 5.

**Componente 7 cerrado el 2026-12-27.** Aprobada una base de unos 60 documentos ([decisión 0021](decisiones/0021-base-de-conocimientos.md)). Escritos los 60 en `runbooks/`; aprobados por Joel. No se trocean ([decisión 0022](decisiones/0022-runbooks-enteros.md)). La ingesta está en `ops_mcp/runbooks.py`.

**Componente 8, búsqueda y citas.** Diseño aprobado ([decisión 0023](decisiones/0023-busqueda-por-palabras.md)). La búsqueda está en `ops_mcp/runbook_search.py` y encuentra el runbook correcto en 14 de 14 consultas (`python -m evals.search`), así que no se añaden embeddings. Ya está conectada al agente, que cita el runbook en el informe ([decisión 0024](decisiones/0024-runbooks-en-el-agente.md)). Medidas las tres versiones: con la búsqueda, 45 de 50 diagnósticos, 50 de 50 citas y el dato del runbook en 35 de 35 (antes, 5). `incident-04` falla siempre con el criterio que fijó Joel, también sin runbooks: es un punto débil conocido. 

**Componente 8 cerrado el 2026-12-27.**

**Componente 12**, defensa ante prompt injection ([decisión 0025](decisiones/0025-defensa-ante-prompt-injection.md)). Sin defensa, el agente cae en 0 de 30 ataques. La tienda ya no copia en los logs direcciones, métodos ni identificadores inventados (`shop/services/safe_text.py`, escrito por Joel). Las instrucciones del agente no se cambian. 

**Componente 12 cerrado el 2026-12-27.**

**Componente 13 cerrado el 2026-12-27.** El visor está en `web/` y publicado en [faro.joelmorera.dev](https://faro.joelmorera.dev), probado en Firefox y en un móvil real. Cada push a `main` lo publica si pasan los tests ([despliegue.md](despliegue.md)). El README y la página de Faro en el portfolio ya cuentan la versión actual. Para verlo en local: `cd web && pnpm install && pnpm dev`. Joel puede repasar cuando quiera las frases de `web/src/conclusions.ts`, `web/src/discoveries.ts` y `web/src/Epilogue.tsx`.

**Siguiente paso:** componente 11, permisos y aprobación humana. Está en el paso «Entender»: no hay diseño ni código. Joel tiene que contestar a tres preguntas:

1. Si Faro propone revertir un despliegue, ¿qué tendría que ver la persona antes de aprobarlo?
2. ¿Dónde se pone el freno, en las instrucciones del agente o en el código? ¿Por qué?
3. La persona aprueba, pero tarda 20 minutos. ¿Qué puede haber cambiado mientras tanto?

**Idea para después del componente 11, sin diseñar ni aprobar:** desplegar el agente, no solo la web. A Joel le interesa y encajaría en el componente 14. Hoy Faro se lanza a mano y lee grabaciones. En pequeño sería: una alarma simulada entra en una cola, el agente se ejecuta en AWS con permisos de solo lectura y un límite de gasto, y deja el informe en un canal, como Slack. Hay que decidir dónde se ejecuta, de dónde lee los datos y cuánto puede gastar.

Otro problema visto en las trazas: en 3 de las 5 investigaciones de `incident-02`, el agente pidió métricas desde las `20:90`, una hora que no existe. Se recupera, pero gasta una llamada. También pidió a `failure_rate_by` campos que no existen en 8 de las 15 investigaciones de `failure-rate` (9 llamadas). Esto último está corregido: la descripción enumera los campos y ya no hay llamadas fallidas ([decisión 0017](decisiones/0017-campos-comparables-y-reconexiones.md)).

La gestión del contexto (4) se deja para cuando los datos digan que hace falta: las investigaciones actuales duran entre 3 y 5 vueltas.

Experimento para las evals: las instrucciones del agente empiezan cortas. Medir si mejora al añadir consejos como «lo que ocurre justo antes del fallo es sospechoso, no culpable».

El resto de decisiones pendientes se toma cuando haga falta.

## Decisiones pendientes

Son propuestas de Claude. Ninguna está aprobada.

| Decisión | Propuesta |
|---|---|
| Modelo de referencia | Opus 5.6 en muy pocas ejecuciones, al final y si queda saldo |
| Agente en vivo en la web | Con acceso y presupuesto limitados. Hoy la web solo enseña grabaciones |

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
| 7 | RAG: ingesta de runbooks | 2 | Claude | [cerrado](componentes/07-ingesta-de-runbooks.md) |
| 8 | RAG: búsqueda y citas | 2 | Joel (búsqueda, corregida por Claude) y Claude (firmas, tests, conexión y medición) | [cerrado](componentes/08-busqueda-y-citas.md) |
| 9 | Evals ampliadas (unos 10 escenarios) y comparativas | 2 | Joel (respuestas, con correcciones de Claude, y predicción) y Claude (fallos, grabaciones y adaptación) | [cerrado](componentes/09-evals-ampliadas.md) |
| 10 | Versión en LangGraph y comparación con el harness propio | 2 | por decidir | pendiente |
| 11 | Permisos y aprobación humana del rollback | 3 | Joel | pendiente |
| 12 | Defensa ante prompt injection | 3 | Joel (validación) y Claude (ataques, tests y conexión) | [cerrado](componentes/12-defensa-ante-prompt-injection.md) |
| 13 | Web: visor de investigaciones (las aprobaciones, con el componente 11) | 4 | Claude | [cerrado](componentes/13-visor-de-investigaciones.md) |
| 14 | Infraestructura en AWS y CI/CD | 4 | Claude | la de la web, [publicada](despliegue.md); el resto, pendiente |
