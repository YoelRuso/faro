# 0023. Búsqueda por palabras con pesos

- Fecha: 2026-12-27
- Estado: aprobada. Búsqueda escrita y medida

## Contexto

El agente necesita encontrar el runbook adecuado entre 60. El agente suele tener el mensaje de error literal, y los runbooks lo citan en sus síntomas.

## Decisión

- Se busca por palabras, en memoria. Las palabras raras pesan más que las comunes (IDF): `log(documentos / documentos que contienen la palabra)`.
- Los documentos `deprecated` no se devuelven nunca. Es más seguro que pedir al agente que no les haga caso.
- Se devuelven como mucho 3 documentos enteros. Si ninguna palabra ayuda, no se devuelve nada.
- Si dos empatan, va primero el más reciente.
- La búsqueda se mide sola, sin gastar saldo, con `evals.search`: 14 consultas, dos por cada incidencia con runbook. Una es el error más repetido del servicio más profundo; la otra, la causa que escribió el agente en `ten-incidents`, antes de que existieran los runbooks. Así no se eligen a mano palabras que favorezcan a la búsqueda.
- La escribe Joel, con correcciones de Claude, que prepara la firma, los tests y las consultas.
- **Predicción de Joel, antes de medir:** el runbook correcto saldrá entre los 3 primeros en 12 de las 14 consultas.

## Alternativas descartadas

- **Empezar con embeddings y pgvector:** añade un modelo, una base de datos y un coste sin saber si mejora algo. Se añadirán solo si la medición muestra que hacen falta.
- **Confiar en los embeddings para separar una guía obsoleta de la vigente:** hablan de lo mismo, así que también quedarían casi empatadas. Lo que las separa es el estado y la fecha.

## Consecuencias

- Cuatro documentos obsoletos no están marcados y pueden aparecer. El agente tendrá que mirar la fecha.
- Una avería sin mensaje de error, descrita con otras palabras, puede no encontrarse.
- En `incident-01` e `incident-06` el error más repetido es el mismo, `PoolTimeout`: con esa consulta sola no se pueden distinguir.

## Resultado

El runbook correcto sale entre los 3 primeros en **14 de 14** consultas, y el primero en 10. Joel predijo 12. Una búsqueda tarda milésimas de segundo.

- **No se añaden embeddings:** la medición no muestra que hagan falta.
- La primera versión tardaba 11 segundos por búsqueda, porque partía los 60 documentos otra vez para cada palabra. Los tests no lo vieron: usan documentos de dos o tres palabras.
- Con `PoolTimeout`, el primer resultado es `search-the-logs`, que no tiene que ver: comparte palabras corrientes del mensaje. El correcto sale el segundo o el tercero.

## Límites de este resultado

- Son 14 consultas, y los runbooks citan los mensajes literales de los logs. Con documentos peor escritos sería más difícil.
- Las consultas no son las que escribirá el agente. Habrá que mirarlas en las trazas.
- La búsqueda casi siempre devuelve algo, también para las tres incidencias sin runbook. Descartarlo depende del agente.
