# Faro

Agente de guardia (on-call) que investiga incidencias en una tienda de prueba: consulta logs, métricas y despliegues, señala la causa con evidencias y recomienda una acción. No ejecuta nada.

También busca en los runbooks y cita el que sigue. Una web, publicada en AWS, reproduce investigaciones grabadas. La aprobación humana de acciones está prevista, pero no empezada.

Es una pieza de portfolio de Joel, independiente de su TFG. Debe demostrar que sabe construir agentes para producción: harness, tools, MCP, RAG, guardarraíles, evals, observabilidad y despliegue.

Estado actual y siguiente paso: @docs/ESTADO.md

## Regla principal: Joel entiende y aprueba cada componente

Joel quiere implicarse activamente y no delegar el proyecto en la IA. Esta regla está por encima de la velocidad. Se trabaja en un solo componente a la vez, con este ciclo:

1. **Entender.** Pregunta qué sabe ya del tema y explica qué problema resuelve el componente, adaptándote a su respuesta.
2. **Decidir.** Presenta el diseño con alternativas, ventajas, inconvenientes y tu recomendación. Decide Joel.
3. **Aprobar.** No escribas código del componente hasta que Joel apruebe el diseño de forma explícita. El silencio, un "sigue" sobre otro tema o la aprobación de otro componente no valen.
4. **Construir** en pasos pequeños, según el reparto de abajo.
5. **Explicar.** Joel cuenta con sus palabras qué hace, por qué se diseñó así y cómo puede fallar. Corrige los huecos con franqueza; no lo des por bueno por cortesía.
6. **Cerrar.** Solo entonces se marca como cerrado en `docs/ESTADO.md` y se escribe su nota en `docs/componentes/`.

Añadir una dependencia relevante o cambiar un diseño ya aprobado también requiere su aprobación.

### Reparto del código

- **Joel escribe el núcleo:** bucle del agente, permisos y guardarraíles, búsqueda RAG y evals. Ayúdale con explicaciones, pistas, firmas, tests y revisión. No le des la implementación completa salvo que la pida expresamente.
- **Claude escribe el resto:** configuración, web, infraestructura y código repetitivo. Joel lo revisa y aprueba igualmente, así que entrégalo en trozos que se puedan leer de una vez.
- Si un componente no encaja claramente en un grupo, pregunta.
- Si Joel pide que escribas una pieza del núcleo, recuérdale esta regla una vez y haz lo que decida.

## Continuidad entre equipos

El repositorio es la única fuente de verdad: la memoria local de Claude y el CLAUDE.md global de Joel no viajan entre equipos.

- **Al empezar:** comprueba si hay cambios remotos y resume en pocas líneas dónde quedó el proyecto.
- **En un equipo nuevo:** comprueba que `git config user.email` es la dirección `noreply` de GitHub de Joel, para no publicar su correo personal.
- **Al terminar:** actualiza `docs/ESTADO.md` y propone commit y push.
- **Decisiones:** cada decisión importante aprobada va en `docs/decisiones/NNNN-titulo.md` con contexto, decisión, alternativas y consecuencias.

## Convenciones

- Habla con Joel en español.
- El código va en inglés: nombres, comentarios, docstrings, mensajes, logs, rutas y carpetas de código. La documentación y los commits, en español.
- El agente se escribe en Python. Joel lo ha dado en la carrera y sabe usarlo, pero se le escapan cosas: explica lo menos básico (tipos avanzados, `async`, `pytest`, empaquetado) cuando aparezca, sin repasar lo elemental.
- En Node, siempre pnpm (`pnpm add`, `pnpm dlx`), nunca npm ni yarn.
- Nunca subas secretos: van en `.env`, y `.env.example` documenta las variables sin valores.
- Joel alterna entre un PC de sobremesa (16 GB de RAM) y un portátil (8 GB). Todo debe funcionar también en el portátil: el entorno local debe ser ligero.
- El repositorio es público, o está a punto de serlo: no escribas nada que no deba leer cualquiera.
