# 5. Trazas

- Diseño aprobado: 2026-12-26
- Cerrado: 2026-12-26
- Código: `harness/trace.py`, `harness/runner.py` y `harness/show_trace.py`
- Decisión: [0011](../decisiones/0011-trazas.md)

## Qué problema resuelve

El informe final no explica dónde se equivocó el agente. La traza permite ver qué pide y qué ejecuta en cada paso, para poder cambiar sus ajustes y que trabaje mejor.

## Cómo funciona

El bucle avisa de cada respuesta del modelo y de cada herramienta. Cada suceso se escribe al momento en un archivo JSON, así que no se pierde nada si el programa se cae.

## Por qué se diseñó así

- **Resultados completos:** sin ellos no se sabría qué vio el agente.
- **Formato propio:** suficiente por ahora. OpenTelemetry llegará en la fase de producción.

## Cómo puede fallar

- El visor recorta los resultados largos. Para ver los datos importantes hace falta `--full`.
- La traza muestra lo que el modelo hace, no su razonamiento interno completo.

## Lo primero que descubrimos con ella

En `incident-03`, el agente señala solo el producto 4, aunque también falla el 2. Le pasó en 2 de 2 ejecuciones. Los avisos de `payments` muestran el importe pero no el producto, así que tiene que seguir las compras una a una, y solo siguió una.

## Preguntas que me harían en una entrevista

**¿Por qué crece el coste en cada vuelta?**
Porque todo lo anterior se vuelve a enviar. En una investigación de 4 vueltas, el historial acabó en 9.860 tokens, pero se pagaron 24.375 de entrada.

**¿Qué diferencia hay entre los logs y las trazas?**
Los logs cuentan qué hace la tienda. Las trazas, qué hace el agente.
