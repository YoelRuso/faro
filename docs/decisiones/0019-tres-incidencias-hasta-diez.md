# 0019. Tres incidencias más, hasta diez

- Fecha: 2026-12-27
- Estado: aprobada. Medida, con nueve informes corregidos a mano

## Contexto

Los arreglos de las decisiones [0017](0017-campos-comparables-y-reconexiones.md) y [0018](0018-describir-al-culpable.md) se hicieron después de ver fallar las siete incidencias, así que sus 31 de 35 aciertos pueden ser optimistas. Además, `checkout` nunca es el culpable y, salvo en `incident-02`, un despliegue justo antes del fallo siempre es la causa.

## Decisión

| Incidencia | Fallo | Qué pone a prueba |
|---|---|---|
| `incident-08` | `short-timeout`: `checkout` 1.8 solo espera 0,1 s a los demás servicios. 30 segundos antes hay un despliegue inocente de `inventory` | Parece `incident-01`, pero `inventory` tarda lo de siempre. Hay dos despliegues sospechosos |
| `incident-09` | `read-only-database`: la base de datos rechaza todos los cambios | El culpable es una base de datos que sí responde. Reiniciarla no es la solución |
| `incident-10` | `stuck-stock-count`: un recuento de existencias se atasca y deja bloqueado el producto 1 | Parece culpa del producto o de `inventory`, pero es el proceso atascado |

- `incident-09` prueba la descripción del culpable; `incident-10`, los campos comparables.
- Mismo reparto que en la [decisión 0016](0016-cuatro-incidencias-nuevas.md): Joel escribe las respuestas y su predicción antes de medir, y el agente no se toca hasta tener el resultado.
- En `incident-10`, el recuento aparece en los logs como parte de `inventory`. Un informe que culpe solo a `inventory`, sin mencionar el recuento, está mal.
- **Predicción de Joel, antes de medir:** `incident-08` acertará 4 de 5; `incident-09`, 3 de 5, e `incident-10`, 4 de 5. En total, 11 de 15.

## Cambios en la tienda

- El tiempo de espera de `checkout` se puede configurar. Sin el fallo sigue siendo de 5 segundos.
- `inventory` espera como mucho 2 segundos a un producto bloqueado. Sin ese límite, las compras del producto 1 acabarían ocupando todas las conexiones y fallaría todo.
- `stock_count.py` cuenta las existencias bloqueando los productos de uno en uno. En `incident-10` hay un primer recuento que termina bien, para que se vea que el segundo no termina.
- Los errores no controlados devuelven un 500 sin cortar la conexión. En la primera grabación de `incident-10`, cada corte podía hacer fallar otra compra que reutilizara la conexión en ese momento: fallaba un 5 % de las compras de productos que no estaban bloqueados. Era un defecto del laboratorio, así que se corrigió y se volvió a grabar.

## Alternativas descartadas

- **`incident-08` sin el despliegue inocente:** bastaría con culpar al último despliegue.
- **Fallo solo al comprar 3 unidades:** se parece demasiado a `incident-04`.
- **El banco limita las peticiones:** es discutible si la culpa es del banco o de `payments`.

## Consecuencias

- Cada experimento pasa de 35 a 50 investigaciones.
- Las siete grabaciones anteriores siguen valiendo: sin los fallos nuevos, los servicios registran lo mismo. El defecto de las conexiones no aparece en `incident-01`, `incident-06` ni `incident-09`, las otras con errores no controlados.

## Resultado

Experimento `ten-incidents`, con el mismo agente que `culprit-component`. Aciertos según el juez:

| Experimento | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | Total | Coste medio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `culprit-component` | 5 | 4 | 4 | 4 | 5 | 4 | 5 | | | | 31 de 35 | 0,0038 $ |
| `ten-incidents` | 5 | 4 | 3 | 5 | 5 | 4 | 5 | 5 | 4 | 2 | 42 de 50 | 0,0039 $ |

- **Predicción de Joel:** 4, 3 y 4. Resultado: 5, 4 y 2. El total coincide, 11 de 15, pero el reparto no.
- **Las incidencias nuevas salen peor que las conocidas:** 11 de 15 (73 %) frente a 31 de 35 (89 %). Son pocas repeticiones, y casi toda la diferencia viene de `incident-10`.
- **Descripción del culpable (0018):** en `incident-09`, el juez da por buena la base de datos como culpable en los cinco informes.
- **Campos comparables (0017):** en `incident-10`, los tres informes que fallan tienen mal la causa y ninguno dice en ella que solo falla el producto 1. Dos no usaron `failure_rate_by`; el tercero sí, y lo cita en las pruebas, pero no en la causa. La herramienta funciona, pero el agente no siempre la usa.
- **Trampa de `incident-08`:** ninguno de los cinco informes culpó al despliegue inocente de `inventory`.

## Joel y el juez

Joel corrigió nueve informes: los cinco de `incident-10` y los cuatro fallos dudosos. Fijó dos criterios para `incident-10`: el culpable tiene que señalar el recuento y la causa tiene que nombrar el producto 1.

- Coincidieron en 25 de 27 notas. En `incident-10`, en las 15.
- Las dos diferencias son la causa de `incident-02-5` y la de `incident-03-1`: el juez las dio por incompletas y Joel las da por buenas.
- Con esas correcciones, el total pasa de 42 a **44 de 50**. Más tarde Joel fijó un criterio más estricto para `incident-04`, con el que serían 39 ([decisión 0024](0024-runbooks-en-el-agente.md)). Las tres incidencias nuevas siguen en 11 de 15.
- `incident-10` se queda en 2 de 5: que el informe no diga en la causa a qué producto afecta es un fallo del agente, no del examen.

## Límites de este resultado

- Joel había visto las notas del juez antes de corregir y respondió a preguntas preparadas por Claude, que propuso las partes que veía claras. No es una corrección a ciegas.
- Se revisaron sobre todo fallos, así que la corrección solo podía subir el total. Los otros 41 informes tienen solo la nota del juez.
- Cuatro de los ocho fallos según el juez están cerca del límite del juez, con una probabilidad de entre 0,3 y 0,5 en la única parte mal: `incident-02-5`, `incident-03-1`, `incident-06-5` e `incident-09-1`.
- Si se cambia el agente después de ver esto, estas tres incidencias dejan de ser una prueba limpia.
