# 6. Evals

- Diseño aprobado: 2026-12-26
- Cerrado: 2026-12-26
- Código: `evals/`
- Decisiones: [0010](../decisiones/0010-criterio-de-las-evals.md), [0012](../decisiones/0012-evals.md) y [0013](../decisiones/0013-dos-jueces.md)

## Qué problema resuelve

Permiten saber si un cambio en las instrucciones, las herramientas o el modelo mejora al agente. Leyendo informes sueltos solo se puede adivinar.

## Cómo funciona

1. `evals.experiment` repite cada incidencia 5 veces y guarda las trazas.
2. `evals.grade` compara cada informe con la respuesta de Joel, usando un modelo como juez.
3. `evals.results` calcula el acierto, el coste medio y las vueltas medias.

Una investigación es correcta solo si acierta el culpable, la causa y la acción.

## Por qué se diseñó así

- **5 repeticiones:** el modelo no responde siempre igual. Así se distingue un fallo casual de uno que se repite.
- **El juez se comprueba con notas hechas a mano**, sin ver antes las suyas, porque también es un modelo y se equivoca.
- **Jev como juez:** empató con Haiku y además indica cuánto duda.
- **El juez no recibe las pruebas del informe.** Es más seguro no dárselas que pedirle que no las lea.

## Cómo puede fallar

- **Un juez demasiado blando** daría una tabla con mucho acierto y escondería a un agente que lo hace mal.
- **El examen puede estar mal.** En `incident-02` el agente fallaba por unos errores que creaba el laboratorio. Al corregirlos pasó de 3 a 5 aciertos de 5, sin tocar al agente. Ante un mal resultado, primero se revisa el examen.
- Con 5 ejecuciones no se ven diferencias pequeñas, y 5 de 5 no significa que nunca falle.
- Las reglas del juez salieron en parte de los mismos informes con los que se comprobó.

## Resultados del experimento `baseline`

| Incidencia | Acierto | Coste medio | Vueltas |
|---|---|---|---|
| `incident-01` | 5 de 5 | 0,0031 $ | 3,4 |
| `incident-02` | 5 de 5 | 0,0055 $ | 4,8 |
| `incident-03` | 0 de 5 | 0,0042 $ | 4,4 |
| Total | 10 de 15 | 0,0043 $ | 4,2 |

## Preguntas que me harían en una entrevista

**¿Cómo sabes que puedes fiarte del juez?**
Porque he comparado sus notas con las mías en informes que corregí sin ver las suyas.

**¿Qué haces si una incidencia sale con 0 de 5?**
Reviso el examen antes que el agente: la grabación, la respuesta correcta y el juez.
