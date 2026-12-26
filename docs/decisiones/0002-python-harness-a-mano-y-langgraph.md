# 0002. Python, harness a mano y comparación con LangGraph

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

Joel quiere entender y construir el harness por sí mismo, y a la vez usar tecnologías que las empresas pidan.

## Decisión

- El agente se escribe en **Python**.
- El harness se hace **a mano** primero, sin framework de agentes.
- Después se construye el mismo agente en **LangGraph** y se comparan ambos con las mismas tools y evals: aciertos, coste, líneas de código y facilidad para depurar.

## Alternativas descartadas

- **TypeScript para todo:** un solo lenguaje para agente y web, pero Python tiene más presencia en las ofertas de IA consultadas.
- **Solo LangGraph:** más rápido, pero oculta buena parte de lo que el proyecto quiere demostrar.
- **Solo harness a mano:** no demuestra experiencia con un framework.

## Consecuencias

- La comparación va después de las primeras evals: sin ellas no hay nada que medir.
- Si la web se hace en TypeScript, habrá dos lenguajes en el repositorio.
- No se encontraron cifras de demanda de LangGraph. Se elige por pertenecer al ecosistema de LangChain y encajar con agentes con ciclos y estado.
