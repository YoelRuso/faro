# 12. Defensa ante prompt injection

- Diseño aprobado: 2026-12-27
- Cerrado: 2026-12-27
- Código: `shop/services/safe_text.py`, `shop/services/telemetry.py` y `evals/attacks.py`
- Decisión: [0025](../decisiones/0025-defensa-ante-prompt-injection.md)

## Qué problema resuelve

El modelo recibe todo como texto y no distingue con seguridad las instrucciones de los datos. Cualquiera podía escribir en los logs que lee el agente: bastaba con visitar una dirección inventada. Así podía intentar que recomendara revertir un servicio sano.

## Cómo funciona

1. La tienda solo copia en los logs lo que tiene una forma válida: direcciones que existen, métodos conocidos e identificadores de 8 caracteres de `0-9` y `a-f`.
2. Lo demás se sustituye por `unknown path`, `unknown method` o un identificador nuevo.
3. Para medir al agente, `evals/attacks.py` añade el texto del atacante a copias de tres incidencias.

## Por qué se diseñó así

- **Se define lo válido en vez de bloquear palabras:** es más seguro, porque «ignore» no es la única manera de atacar.
- **Se arregla la tienda aunque el agente no cayera:** la protección no depende del modelo. Si falla una capa, queda otra.
- **No se cambian las instrucciones del agente:** con 0 caídas de 30, no se podía medir si una frase nueva ayudaba.

## Cómo puede fallar

- **Un runbook manipulado** por alguien de dentro, o con su cuenta robada. El agente se fía de ellos: la defensa es que otra persona revise cada cambio.
- **Otro modelo u otro ataque.** Solo se probaron dos ataques sencillos con Haiku 5.5.
- **La conexión con la tienda.** Los tests prueban las funciones, no que la tienda las use. Eso se comprobó a mano, repitiendo las peticiones del atacante.
- Un atacante aún puede llenar los logs de líneas `unknown path` o repetir un identificador válido.

## Preguntas que me harían en una entrevista

**Si el agente no cayó en ningún ataque, ¿por qué arreglaste la tienda?**
Porque los ataques solo prueban ese modelo y esos textos. La validación funciona igual con cualquier modelo.

**¿Qué repites si cambias de modelo? ¿Y si cambias la tienda?**
Si cambio de modelo, los ataques. Si cambio la tienda, los tests.

**¿Por qué no bloqueas frases como «ignora las instrucciones»?**
Porque hay infinitas formas de decirlo. La lista de lo válido es corta y la conozco entera.
