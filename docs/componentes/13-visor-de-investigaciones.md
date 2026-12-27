# 13. Visor de investigaciones

- Diseño aprobado: 2026-12-27
- Cerrado: 2026-12-27
- Código: `web/`
- Decisiones: [0026](../decisiones/0026-visor-de-investigaciones.md) y [0027](../decisiones/0027-publicar-la-web-en-aws.md)
- Publicado en [faro.joelmorera.dev](https://faro.joelmorera.dev)

## Qué problema resuelve

Las trazas y los informes demuestran que el agente funciona, pero casi nadie va a leerlos. El visor lo enseña en un minuto a quien no conoce el proyecto.

## Cómo funciona

1. La web lleva dentro once grabaciones: las diez incidencias y un ataque. Siempre la primera repetición, no la mejor.
2. De cada grabación saca qué consultó el agente y qué recibió, y mueve al muñeco por el mapa.
3. Al final marca el culpable y dice si acertó, según las notas guardadas.

No hay servidor ni se llama al modelo cuando alguien la visita: es gratis, no se puede abusar de ella y siempre enseña lo mismo.

## Qué escribió Faro y qué no

- **Faro:** sus consultas y el informe, que está en inglés en «Ver el informe».
- **Nosotros:** todo lo demás, también las frases que cuentan qué descubre y la conclusión. Son un resumen de la grabación.

## Cómo puede fallar

- **Que una cifra no sea verdad.** Un test compara las del cierre con las notas guardadas. Si no coinciden, no se publica.
- **Que una frase cuente algo que no pasó.** Los tests no lo detectan: hay que leerla junto a la grabación.
- **Que parezca que el agente trabaja en directo.** Son grabaciones, y hay que decirlo.
- La traza no guarda el razonamiento del modelo: se ve qué hace, no qué piensa.

## Preguntas que me harían en una entrevista

**¿El agente se está ejecutando cuando abro la web?**
No. La web reproduce grabaciones reales y no llama al modelo.

**¿Esas frases las ha escrito el modelo?**
No. Faro escribió el informe y nosotros lo demás.
