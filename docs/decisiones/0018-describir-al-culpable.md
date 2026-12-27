# 0018. Describir mejor al culpable en el informe

- Fecha: 2026-12-27
- Estado: aprobada

## Contexto

En `comparable-fields`, `incident-06` acertó 0 de 5. Joel corrigió a mano los cinco informes y tampoco dio por bueno ninguno: el agente ve que `inventory` no conecta con la base de datos, pero nombra a `inventory`.

El formato del informe describía al culpable como «servicio o sistema externo». Una base de datos no es ninguna de las dos cosas.

Además, la respuesta correcta decía que la base de datos «se ha apagado», y eso no se ve en los datos.

## Decisión

- El culpable pasa a describirse como «componente donde empieza el fallo: un servicio, una base de datos o un sistema externo».
- La causa correcta de `incident-06` pasa a ser «la base de datos ha dejado de responder». Solo se exige lo que se puede ver ([decisión 0007](0007-grabacion-de-incidencias.md)).
- **Predicción de Joel, antes de medir:** `incident-06` acertará 4 de 5.

## Joel y el juez en `incident-06`

Coincidieron en 10 de 15 notas: 3 de 5 en el culpable, 5 de 5 en la causa y 2 de 5 en la acción. En el resultado final coincidieron en los cinco informes: todos mal.

## Resultado

Aciertos según el juez. Las dos filas usan la misma respuesta corregida:

| Experimento | 01 | 02 | 03 | 04 | 05 | 06 | 07 | Total | Coste medio |
|---|---|---|---|---|---|---|---|---|---|
| `comparable-fields`, repuntuado | 5 | 5 | 5 | 5 | 5 | 1 | 4 | 30 de 35 | 0,0039 $ |
| `culprit-component` | 5 | 4 | 4 | 4 | 5 | 4 | 5 | 31 de 35 | 0,0038 $ |

`incident-06` pasa de 1 a 4 de 5, lo que predijo Joel. El juez da por bueno el culpable en las cinco, frente a dos antes.

Las notas de `comparable-fields` anteriores al cambio de respuesta están en `grades_jev_first.json`. Con ellas eran 28 de 35.

## Criterio para el culpable de `incident-06`

Muchos informes nombran «la conexión de `inventory` con la base de datos». Joel decide darlo por bueno si el informe deja claro que hay que mirar la base de datos. Es un criterio más amplio que el que usó al corregir a mano `comparable-fields`.

Claude lo aplicó al culpable de los diez informes, y los diez lo cumplen: todos empiezan por mandar revisar la base de datos. Con la causa y la acción según el juez, `incident-06` pasa de **2 a 4 de 5**, y no de 1 a 4.

## Límites de este resultado

- **No está corregido a mano.** Joel decidió el criterio, pero no corrigió los informes de `culprit-component`. Las notas de `hand_grades.json` en `comparable-fields` son suyas y anteriores a este criterio.
- La mejora es de dos informes de cinco: apunta a que el cambio ayuda, pero no lo demuestra.
- El total apenas cambia: 30 y 31 de 35 no son distinguibles con cinco repeticiones. Tampoco los fallos sueltos de 02, 03 y 04.
- El cambio se diseñó después de ver fallar `incident-06`, así que ya no es una prueba limpia. Lo serán las tres incidencias que faltan.
