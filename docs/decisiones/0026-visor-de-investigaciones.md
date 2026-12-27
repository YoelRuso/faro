# 0026. Visor de investigaciones

- Fecha: 2026-12-27
- Estado: aprobada. En construcción

## Contexto

Joel quiere ver al agente en acción y enseñarlo en una web propia. Su portfolio ya muestra dos investigaciones, pero resumidas a mano.

## Decisión

- Una web en `web/` que reproduce **trazas guardadas**, sin servidor ni clave.
- Muestra la alarma, las vueltas con lo que pide y recibe el agente, el informe y si acertó.
- Once investigaciones: las diez incidencias de `with-search` y un ataque de `no-defense`, la orden en `incident-08`. Siempre **la primera repetición**, para no escoger las que quedan mejor. `incident-04` sale como fallo.
- Botones para reproducir, pausar y avanzar. Las investigaciones duraron menos de 20 segundos, demasiado poco para leerlas a su ritmo real.
- Textos en español y trazas en inglés, como son. La versión en inglés, más adelante.
- React, Vite, TypeScript y Vitest, con pnpm.
- Orden: leer las trazas, la pantalla quieta, la reproducción y el subdominio.

Lo escribe Claude y Joel lo revisa por partes.

## Cambio de diseño: del informe al mapa

La primera pantalla enseñaba todo a la vez: consultas, tablas e informe. Joel la descartó por plana y con demasiado texto: la mayoría no lo leería. Aprobó otra, donde la investigación se cuenta con un mapa:

1. Una portada con el titular «El agente de IA que está de guardia» y el agente, un muñeco de píxeles con los colores de un faro.
2. Cinco escenas que cambian al bajar y explican el problema: «Imagina que tienes una tienda online», las compras fallan a la 01:37 y habría que leer 21.266 líneas, casi 6 horas a una por segundo. Faro lo encontró en 13 segundos.
3. El muñeco baja con el visitante hasta el mapa, y la investigación empieza sola.
4. Arriba queda fijo el aviso: la avería, la hora, qué notan los clientes y cuántas compras fallan. El móvil de un cliente intenta comprar, espera lo mismo que en la grabación y recibe el error. El cielo es de noche, de tarde o de día según la hora.
5. Camina hasta cada sitio que consulta. Las métricas de la traza dicen si va normal, lento o con errores.
6. Se marca el culpable, con una frase. Para elegir otra sin perder de vista el mapa, hay una tira con las once al pie; en el móvil, dos flechas junto al aviso.

Debajo del mapa, un cierre corto cuenta lo que enseñó construir el agente: en `incident-03`, una instrucción más no sirvió y una herramienta más sí. Lleva las cifras de los experimentos con sus límites, y un test las compara con las notas guardadas.

Joel eligió el titular, los colores del muñeco, que camine por el mapa y que el scroll solo lleve hasta él. Antes se probaron un faro fijo que giraba su luz y una apuesta del visitante sobre el culpable. La apuesta se quitó porque obligaba a parar antes de ver trabajar al agente.

- Los datos originales y el informe completo están en un panel lateral, para quien quiera comprobarlo.
- **Las frases finales están escritas a mano** (`web/src/conclusions.ts`), porque los informes son largos y están en inglés. El resto sale de la traza.
- Las cinco escenas usan los números y las líneas reales de `incident-06`, la primera que se ve en el mapa. Joel las pidió porque pasar de la portada al mapa dejaba perdido a quien no conoce el proyecto.
- No se usa React Bits: añadía GSAP, y su licencia no permite redistribuir los componentes, algo que encaja mal con un repositorio público con licencia MIT. El efecto de las palabras que se iluminan está hecho a medida.
- La reproducción va a un ritmo fijo, pensado para leer cada frase, y no al real.
- Al lado de cada consulta se lee qué descubre. Las frases de `web/src/discoveries.ts` se escribieron a mano a partir de lo que recibió el agente. Cuentan lo que dicen los datos, no lo que piensa el modelo, porque la traza no lo guarda.
- Se usa shadcn/ui, por petición de Joel: lo usará en sus prácticas. Copia el código de cada componente en `web/src/components/ui/`. Añade Tailwind, Radix, los iconos de Lucide, la letra Geist y sus utilidades.

## Alternativas descartadas

- **Lanzar investigaciones reales desde la web:** gasta saldo y necesita proteger la clave. Se puede añadir después con la misma pantalla.
- **HTML y JavaScript sin framework:** es más ligero, pero se complica al crecer.

## Consecuencias

- Las trazas no guardan el razonamiento del modelo: se ve qué hace, no qué piensa.
- Joel quiere publicarla en un subdominio propio. El despliegue crea recursos en AWS y se aprobará aparte.
