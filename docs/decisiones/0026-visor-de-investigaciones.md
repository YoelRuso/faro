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
2. Al bajar, el muñeco baja con el visitante hasta el mapa, y la investigación empieza sola.
3. Camina hasta cada sitio que consulta. Las métricas de la traza dicen si va normal, lento o con errores.
4. Se marca el culpable, con una frase.

Joel eligió el titular, los colores del muñeco, que camine por el mapa y que el scroll solo lleve hasta él. Antes se probaron un faro fijo que giraba su luz y una apuesta del visitante sobre el culpable. La apuesta se quitó porque obligaba a parar antes de ver trabajar al agente.

- Los datos originales y el informe completo están en un panel lateral, para quien quiera comprobarlo.
- **Las frases finales están escritas a mano** (`web/src/conclusions.ts`), porque los informes son largos y están en inglés. El resto sale de la traza.
- La reproducción va a un ritmo fijo, de 1,3 segundos por consulta más el paseo, y no al real.
- Se usa shadcn/ui, por petición de Joel: lo usará en sus prácticas. Copia el código de cada componente en `web/src/components/ui/`. Añade Tailwind, Radix, los iconos de Lucide, la letra Geist y sus utilidades.

## Alternativas descartadas

- **Lanzar investigaciones reales desde la web:** gasta saldo y necesita proteger la clave. Se puede añadir después con la misma pantalla.
- **HTML y JavaScript sin framework:** es más ligero, pero se complica al crecer.

## Consecuencias

- Las trazas no guardan el razonamiento del modelo: se ve qué hace, no qué piensa.
- Joel quiere publicarla en un subdominio propio. El despliegue crea recursos en AWS y se aprobará aparte.
