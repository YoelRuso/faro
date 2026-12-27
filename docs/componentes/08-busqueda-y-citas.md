# 8. Búsqueda y citas

- Diseño aprobado: 2026-12-27
- Cerrado: 2026-12-27
- Código: `ops_mcp/runbook_search.py`, `harness/config.py`, `evals/search.py`, `evals/citations.py` y `evals/facts.py`
- Decisiones: [0023](../decisiones/0023-busqueda-por-palabras.md) y [0024](../decisiones/0024-runbooks-en-el-agente.md)

## Qué problema resuelve

El agente encuentra la causa en los logs, pero no sabe cómo actúa la empresa: a quién avisar o qué no tocar. La búsqueda le trae los runbooks que hablan de su problema, y el informe dice cuál ha seguido.

## Cómo funciona

1. El agente busca, normalmente con el mensaje de error literal.
2. Cada runbook suma el peso de las palabras que comparte con la consulta. Las palabras raras pesan más: `timeout` distingue, `to` no.
3. Se devuelven los 3 mejores, enteros. Los marcados como obsoletos no salen nunca, y en un empate va primero el más reciente.
4. El agente compara los síntomas, sigue uno o dice que ninguno encaja, y lo cita en el informe.

## Por qué se diseñó así

- **Sin embeddings:** primero se probó si funcionaba bien sin ellos. El runbook correcto salía en 14 de 14 consultas, así que no hacían falta.
- **Los obsoletos se quitan desde el código:** es más seguro que pedir al agente que no les haga caso.
- **La cita se comprueba con código, y el dato, con el juez:** citar una guía no demuestra que se haya seguido.

## Cómo puede fallar

- **Una avería contada con otras palabras** puede no encontrarse. Los runbooks de esta prueba citan los errores literales.
- **Una guía equivocada influye aunque se descarte.** En `incident-04`, el agente repite el detalle con el que descartó una trampa y no dice que se rechazan los importes altos.
- **Los tests pequeños no ven los problemas de velocidad.** La primera versión partía los 60 documentos otra vez para cada palabra: unas 300.000 lecturas y 11 segundos. En los tests eran unas 48, y no se notaba. Ahora cada documento se lee una vez.
- Una palabra que no está en ningún runbook no tiene peso. Por eso se usa `weights.get(word, 0)`: con `weights[word]`, la búsqueda se rompería.

## Resultados

| Versión | Diagnóstico, según el juez | Cita correcta | Dato en la acción | Coste medio |
|---|---|---|---|---|
| Sin runbooks | 42 de 50 | | 5 de 35 | 0,0039 $ |
| Con la búsqueda | 45 de 50 | 50 de 50 | 35 de 35 | 0,0043 $ |
| Con todos en las instrucciones | 39 de 50 | 50 de 50 | 35 de 35 | 0,0077 $ |

Lo demostrado es que el agente sigue la guía. La diferencia en el diagnóstico no es concluyente.

## Preguntas que me harían en una entrevista

**¿Por qué tu RAG no usa embeddings?**
Porque hicimos una prueba primero y vimos que no hacían falta: la búsqueda por palabras ya lo hacía bien. Los añadiría si los documentos no citaran los errores literales o si la medición empezara a fallar.

**¿Cómo sabes que el agente usa el runbook y no solo lo cita?**
Porque compruebo un dato que no está en los logs. Sin runbooks aparecía en 5 de 35 informes; con ellos, en 35 de 35.

**¿Compensa el RAG frente a dar todos los documentos al modelo?**
Con 60 documentos cuesta un 44 % menos por investigación y no acierta menos. Con miles, dárselos todos sería imposible.
