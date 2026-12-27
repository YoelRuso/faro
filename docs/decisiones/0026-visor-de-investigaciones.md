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

## Alternativas descartadas

- **Lanzar investigaciones reales desde la web:** gasta saldo y necesita proteger la clave. Se puede añadir después con la misma pantalla.
- **HTML y JavaScript sin framework:** es más ligero, pero se complica al crecer.

## Consecuencias

- Las trazas no guardan el razonamiento del modelo: se ve qué hace, no qué piensa.
- Joel quiere publicarla en un subdominio propio. El despliegue crea recursos en AWS y se aprobará aparte.
