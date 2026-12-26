# 3. Bucle del agente

- Diseño aprobado: 2026-12-26
- Cerrado: 2026-12-26
- Código: `harness/` y `tests/test_loop.py`
- Decisión: [0009](../decisiones/0009-bucle-del-agente.md)

## Qué problema resuelve

El modelo solo devuelve texto o peticiones. El bucle es el programa que ejecuta lo que pide, le devuelve el resultado y decide cuándo parar.

## Cómo funciona

En cada vuelta se envía el historial al modelo. Si pide herramientas, se ejecutan, se guarda el resultado y se repite. Si ha terminado, entrega el informe.

El orden de las comprobaciones importa:

1. `end_turn`: entrega el informe, aunque se haya pasado del presupuesto. Ya está hecho y pagado.
2. Cualquier motivo que no sea `tool_use`: para como incompleto.
3. Coste de 0,05 $ o más: para como incompleto.
4. En otro caso, usa la herramienta y sigue, hasta 15 vueltas.

## Por qué se diseñó así

- **Se envía el historial completo** porque el modelo no tiene memoria. Sin él no sabría qué investiga y podría repetir lo mismo. La caché solo abarata el reenvío, no lo evita.
- **Cada resultado lleva el `id` de su petición.** El nombre no basta: el modelo puede pedir la misma herramienta dos veces a la vez, con distintos servicios.
- **Los errores de las herramientas vuelven al modelo** para que pueda corregirse.

## Cómo puede fallar

- El límite de coste se mira después de cada llamada, así que se puede superar un poco.
- Si se corta la conexión con la API más allá de los reintentos del SDK, se pierde la investigación.
- El modelo no siempre responde igual: acertar una vez no demuestra que acierte siempre.

## Primeras investigaciones reales

Una ejecución por incidencia, con Claude Haiku 5.5:

| Incidencia | Resultado | Vueltas | Coste |
|---|---|---|---|
| `incident-01` | Correcto, con todas las pruebas | 3 | 0,0023 $ |
| `incident-02` | Correcto. Descarta el despliegue inocente | 4 | 0,0049 $ |
| `incident-03` | Causa correcta, pero solo señala el producto 4 y también fallaba el 2 | 5 | 0,0061 $ |

## Preguntas que me harían en una entrevista

**¿Qué puede parar el bucle?**
Que termine, que llegue a un límite de vueltas o coste, o que algo vaya mal, como una respuesta cortada. Pedir una herramienta no lo para: lo hace seguir.

**¿Por qué no usar el bucle automático del SDK?**
Para controlar los límites y los permisos, y para entender qué hace por debajo.
