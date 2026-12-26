# 0003. Claude Haiku 5.5 como modelo

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

El agente necesita un modelo que use bien las tools y que sea barato de repetir, porque cada eval se ejecuta muchas veces. Joel tiene 5 € de saldo en la API de Claude y 5 € en la de Gemini.

## Decisión

Usar **Claude Haiku 5.5** (`claude-haiku-5-5`), con un solo proveedor para el agente.

## Alternativas descartadas

- **Claude Sonnet 5.6 y Opus 5.6:** 20 y 40 veces más caros por token. Con este saldo no permiten repetir las evals.
- **Gemini:** Joel tiene saldo, pero prefiere Haiku.
- **GPT-6 Luna:** precio similar según un comparador, sin saldo disponible.

## Consecuencias

- Precio: 0,10 $ por millón de tokens de entrada y 0,50 $ de salida, en prompts de hasta 100.000 tokens. Por encima, 0,50 $ y 2,50 $: la gestión del contexto debe evitar pasar de ahí.
- Estimación sin medir: unos 0,0125 $ por investigación (100.000 tokens de entrada y 5.000 de salida en total), unas 400 con el saldo actual.
- El harness necesita un límite de coste por ejecución desde la primera versión.
