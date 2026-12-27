# 0019. Tres incidencias más, hasta diez

- Fecha: 2026-12-27
- Estado: aprobada. Sin medir todavía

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
