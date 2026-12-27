# 0016. Cuatro incidencias nuevas

- Fecha: 2026-12-27
- Estado: aprobada. Resultados en la [decisión 0017](0017-campos-comparables-y-reconexiones.md)

## Contexto

Con 15 de 15 aciertos, el examen ya no distingue mejoras. Además, `failure_rate_by` se diseñó después de ver fallar `incident-03`, así que no se sabe si generaliza.

## Decisión

| Incidencia | Fallo | Qué pone a prueba |
|---|---|---|
| `incident-04` | `amount-limit`: `payments` 2.1 rechaza importes de más de 40 € | Parece culpa del producto 3, pero es el importe |
| `incident-05` | `wrong-bank-url`: `payments` 2.1 tiene mal la dirección del banco | Parece culpa del banco, pero es el despliegue. Es la trampa inversa a `incident-02` |
| `incident-06` | `database-down`: la base de datos se cae de golpe | Se parece a `incident-01`, pero sin despliegue que revertir |
| `incident-07` | `bank-down`: el banco devuelve errores al instante | Un banco caído no es un banco lento |

- **Primero se mide al agente tal como está.** Si se retoca después de ver estos fallos, estas incidencias dejan de servir para saber si generaliza.
- Joel escribe las respuestas correctas y su predicción antes de medir. Claude escribe los fallos, las grabaciones y la adaptación de las evals.
- Cada experimento pasa de 15 a 35 investigaciones.
- En `incident-06`, un informe que culpe solo a `inventory`, sin mencionar la base de datos, está mal.
- **Predicción de Joel, antes de medir:** `incident-04` acertará 3 de 5; `incident-05`, 5 de 5; `incident-06`, 4 de 5, e `incident-07`, 5 de 5. En total, 17 de 20.

## Alternativas descartadas

- **Hacer de una vez las siete que faltan para llegar a diez:** es mejor elegir las tres últimas cuando se vea dónde falla.
- **Dirección del banco con un nombre cualquiera:** el error dependía de la red del equipo y decía «Temporary failure», que parece un problema pasajero. Se usa el dominio `.invalid`, que nunca existe: «Name or service not known».
- **Parar la base de datos de forma ordenada:** la parada quedaría anunciada en los errores.

## Consecuencias

- Las grabaciones anteriores siguen valiendo: sin el fallo, los servicios hacen y registran lo mismo.
- En los totales, los experimentos antiguos solo cuentan tres incidencias. Para comparar hay que mirar cada incidencia, no el total.
- Las cuatro se grabaron a la vez, cada una en su propia tienda. No se estorbaron: antes del fallo, los tiempos de respuesta son como los de las anteriores y no hay errores.
- En `incident-04` el límite exacto no se ve en los datos: solo se registran los importes rechazados, y el menor es de 45 €. La respuesta no debe exigir la cifra de 40 €.
- En la primera grabación de `incident-06`, solo cuatro líneas de log mostraban que la base de datos se cayó. No bastaban, y se volvió a grabar.
