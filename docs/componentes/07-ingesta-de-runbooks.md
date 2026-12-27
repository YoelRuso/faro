# 7. Ingesta de runbooks

- Diseño aprobado: 2026-12-27
- Cerrado: 2026-12-27
- Código: `runbooks/` y `ops_mcp/runbooks.py`
- Decisiones: [0021](../decisiones/0021-base-de-conocimientos.md) y [0022](../decisiones/0022-runbooks-enteros.md)

## Qué problema resuelve

Los runbooks son los procesos que una empresa escribe para actuar en casos concretos: a quién avisar o qué no tocar. Eso no se puede deducir de los logs. La ingesta los lee y los deja listos para buscarlos y pasárselos al modelo.

## Cómo funciona

1. Lee los 60 documentos de `runbooks/`.
2. Comprueba que la cabecera de cada uno tenga título, servicio, estado y fecha válidos.
3. Guarda cada documento entero, con su cabecera.

## Por qué se diseñó así

- **Sin trocear:** así se conserva todo el contexto. Ningún documento pasa de 200 palabras. Habría que trocearlos si fueran muy largos.
- **La cabecera también va en el texto:** es lo único que lee el modelo. Los campos sueltos son para nuestro código.
- **Un archivo mal escrito detiene la carga.** Si se saltara, no sabríamos que ha desaparecido de la búsqueda.

## Cómo puede fallar

- **Dos guías se contradicen.** Sin la fecha y el estado, el agente no sabría cuál usar y podría elegir la equivocada.
- Cuatro documentos obsoletos no están marcados: solo se detectan comparando su fecha con la de la versión nueva.
- La carga comprueba el formato, no si el contenido es correcto.
- Los documentos son inventados y están escritos para estas diez incidencias.

## Preguntas que me harían en una entrevista

**¿Qué diferencia hay entre la base de conocimientos y el RAG?**
La base son los documentos. El RAG es el proceso de buscar en ellos y pasarle al modelo lo encontrado.

**¿Por qué no troceaste los documentos?**
Porque los medí y ya eran del tamaño de un trozo. Partirlos habría separado los consejos de su fecha y de sus síntomas.

**¿Con 60 documentos hace falta un RAG?**
Por tamaño, no: caben todos en cada llamada. Por eso se comparará con dárselos todos al modelo.
