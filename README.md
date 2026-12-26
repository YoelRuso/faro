# Faro

Agente de guardia que investiga incidencias en la nube: reúne evidencias de logs, métricas y despliegues, consulta runbooks y propone acciones que una persona aprueba.

**Estado:** en construcción. De momento solo existe la tienda de prueba que vigilará el agente. El avance está en [docs/ESTADO.md](docs/ESTADO.md) y las decisiones en [docs/decisiones](docs/decisiones).

## Arrancar la tienda de prueba

Requisitos: Docker con Compose.

```sh
cd shop
docker compose up -d --build     # arrancar
docker compose logs -f client   # ver las compras
docker compose exec checkout tail -f /data/logs.jsonl   # ver los logs
docker compose down              # apagar; los registros se conservan
docker compose down -v           # apagar y borrar también los registros
```

La tienda escribe tres archivos en `/data`: `logs.jsonl`, `metrics.jsonl` y `deployments.jsonl`.

## Continuar en otro equipo

Requisitos: Git y acceso al repositorio. Para trabajar con Claude Code, ábrelo en la raíz: `CLAUDE.md` carga las reglas y el estado del proyecto.

```sh
gh repo clone YoelRuso/faro
cd faro
claude
```
