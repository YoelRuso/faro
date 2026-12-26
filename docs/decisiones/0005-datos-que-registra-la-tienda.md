# 0005. Datos que registra la tienda

- Fecha: 2026-12-26
- Estado: aprobada

## Contexto

El agente solo conoce la tienda por sus logs, métricas y despliegues. Lo que cuenten decide lo difícil que es encontrar la causa.

## Decisión

Registran datos `checkout`, `inventory` y `payments`. El banco no, porque es externo.

- **`request_id`:** nace en `checkout` y viaja con la compra por todos los servicios.
- **Despliegues vagos:** indican servicio, versión y un mensaje breve, sin el valor que cambió.
- **Esperas en `inventory`:** publica cuántas peticiones esperan una conexión a la base de datos.

## Alternativas descartadas

- **Sin `request_id`:** con muchas compras a la vez no se sabría qué líneas van juntas.
- **Despliegues detallados** (`DB_MAX_CONNECTIONS: 20 → 2`): el agente casi leería la respuesta.
- **Sin métrica de esperas:** el agente solo podría suponer que el pool está agotado.

## Consecuencias

El agente tiene que relacionar un despliegue poco explícito con los síntomas, pero dispone de una evidencia para confirmar la causa.
