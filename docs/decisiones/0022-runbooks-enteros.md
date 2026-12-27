# 0022. Los runbooks no se trocean

- Fecha: 2026-12-27
- Estado: aprobada

## Contexto

En un RAG es habitual partir los documentos en trozos, para que la búsqueda sea más precisa. Los 60 documentos tienen entre 104 y 196 palabras.

## Decisión

- Cada documento se busca y se entrega entero, con su cabecera.
- La ingesta la escribe Claude, en `ops_mcp/runbooks.py`: lee los archivos y comprueba la cabecera. Un archivo mal escrito detiene la carga y dice cuál es y por qué.
- La cabecera se lee sin añadir ninguna dependencia.

## Alternativas descartadas

- **Por secciones:** el agente podría recibir «reinicia la base de datos» sin ver que la guía está obsoleta, ni su fecha, ni sus síntomas.
- **Por secciones, con la cabecera copiada en cada una:** conserva el estado y la fecha, pero pasa de 60 a unos 240 trozos y sigue ocultando las demás secciones.

## Consecuencias

Si llegan documentos largos, habrá que volver a decidirlo.
