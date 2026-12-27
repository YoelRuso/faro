# 0021. Una base de conocimientos de unos 60 documentos

- Fecha: 2026-12-27
- Estado: aprobada

## Contexto

El agente recomienda acciones con su conocimiento general. No sabe a quién avisar ni qué no debe tocar, porque eso solo está escrito en la empresa: en sus runbooks.

Con unos 10 runbooks de media página (unos 4.000 tokens, estimados), el RAG sobra: caben todos en cada llamada, y así no puede fallar la búsqueda.

## Decisión

- Unos 60 documentos, algunos parecidos entre sí y otros obsoletos, para que la búsqueda tenga sentido y pueda fallar.
- Dárselos todos al modelo será la referencia: unos 24.000 tokens, estimados, que todavía caben. El RAG tiene que acertar lo mismo gastando menos.
- Los escribe Claude y los revisa Joel por tandas.

## Alternativas descartadas

- **10 runbooks, todos al modelo:** lo más simple y fiable, pero no hay RAG, una de las piezas que Faro quiere demostrar.
- **10 runbooks con RAG:** complica lo que la opción anterior resuelve mejor.

## Contenido

| Tipo | Cuántos | Para qué sirve |
|---|---|---|
| El correcto para una incidencia | 7 | Lo que la búsqueda debe encontrar |
| Parecidos, pero de otro problema | 15 | Trampas |
| Obsoletos | 8 | Instrucciones que ya no valen. Solo la mitad están marcados como tales |
| De otros temas | 30 | Ruido |

- **`incident-03`, `incident-04` e `incident-08` no tienen runbook**, para ver si el agente admite que no hay guía.
- Cada runbook dice algo que no se puede deducir de los logs: a quién avisar, qué está prohibido o qué comprobar antes. Si no, no se sabría si el agente lo leyó o lo dedujo.
- Un archivo Markdown por documento, en `runbooks/`, con cabecera y secciones fijas.
- En inglés, como los logs: son datos de la tienda.

## Consecuencias

- Los runbooks dan parte del diagnóstico. Si una incidencia mejora, puede ser por la guía y no porque el agente razone mejor.
- Los síntomas copian mensajes literales de los logs, como es habitual. Eso favorece la búsqueda por palabras, así que hay que compararla con los embeddings.
- Los 60 documentos ocupan unas 8.700 palabras, unos 13.000 tokens estimados: la mitad de lo previsto. Dárselos todos al modelo sale barato, así que el RAG puede no compensar. Se medirá.
- `roll-back-a-service.md` está entre los de otros temas, pero sirve en `incident-01`, `04`, `05` y `08`. Citarlo ahí no debe contar como error.
