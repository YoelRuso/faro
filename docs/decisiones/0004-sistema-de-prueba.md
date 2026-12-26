# 0004. Sistema de prueba

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

Para saber si el agente acierta hacen falta incidencias con una causa conocida, repetibles y con pistas realistas.

## Decisión

Una tienda mínima con tres servicios (`checkout`, `inventory` y `payments`), un banco simulado (`bank`), una base de datos y un cliente (`client`) que compra sin parar.

- Servicios en Python con FastAPI, en Docker Compose.
- PostgreSQL como base de datos.
- Logs, métricas y despliegues en archivos JSON, una línea por evento. El agente solo accede a ellos a través del servidor MCP.
- Cada incidencia se graba y las evals reutilizan la grabación.
- La respuesta correcta se guarda donde el agente no pueda leerla.

### Fallos de la fase 1

| | Síntoma | Causa | Solución |
|---|---|---|---|
| A | Casi todas las compras fallan | Despliegue de `inventory` con pocas conexiones a la base de datos | Rollback |
| B | Las compras agotan el tiempo de espera (5 s) | El banco externo va lento. Pista falsa: un despliegue inofensivo de `inventory` | Avisar al banco; el rollback no sirve |
| C | Solo fallan algunos productos | Una carga del catálogo dejó precios negativos y `payments` los rechaza | Corregir los datos |

Ruido: rechazos normales por falta de stock o por pedir demasiada cantidad.

## Alternativas descartadas

- **Un solo programa que lo simule todo:** más simple, menos realista.
- **SQLite:** más ligera, pero el fallo A pierde realismo.
- **Prometheus y Loki:** más usados en empresas, pero pesados para 8 GB de RAM. Se pueden añadir después sin tocar el agente.
- **Provocar los fallos en vivo en cada eval:** más lento y nunca idéntico.

## Consecuencias

Las grabaciones sirven para investigar, pero no para probar acciones: el rollback de la fase 3 necesitará la tienda en marcha.
