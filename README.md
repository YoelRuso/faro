# Faro

Agente de guardia que investiga incidencias en la nube: reúne evidencias de logs, métricas y despliegues, consulta runbooks y propone acciones que una persona aprueba.

**Estado:** en construcción. Existen la tienda de prueba, el servidor MCP y un primer bucle del agente. El avance está en [docs/ESTADO.md](docs/ESTADO.md) y las decisiones en [docs/decisiones](docs/decisiones).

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

Con la tienda en marcha, `lab.py` la rompe a propósito:

```sh
python3 lab.py small-pool    # fallo A: inventory se queda sin conexiones
python3 lab.py slow-bank     # fallo B: el banco va lento, con una pista falsa
python3 lab.py bad-catalog   # fallo C: precios negativos
python3 lab.py repair        # volver a la normalidad
```

La tienda escribe tres archivos en `/data`: `logs.jsonl`, `metrics.jsonl` y `deployments.jsonl`.

## Incidencias grabadas

`recordings/` contiene lo que ve el agente en cada incidencia: la alerta, los logs, las métricas y los despliegues. `answers/` contiene las respuestas correctas, que el agente no ve.

Para grabar otra (tarda unos 6 minutos):

```sh
cd shop
python3 record.py small-pool incident-04
```

## Servidor MCP

Requisitos: Python 3.12 o superior.

```sh
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/pytest                                   # tests
.venv/bin/python -m ops_mcp.server incident-01     # arrancar con una incidencia
```

## Lanzar el agente

Gasta saldo de la API de Claude, con un límite de 0,05 $ por investigación.

```sh
ant auth login   # o define ANTHROPIC_API_KEY. CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
.venv/bin/python -m harness incident-01
.venv/bin/python -m harness.show_trace     # ver paso a paso la última investigación
```

Cada investigación guarda su traza completa en `traces/`, fuera de Git.

## Evals

```sh
.venv/bin/python -m evals.experiment baseline      # 15 investigaciones, unos 0,06 $
.venv/bin/python -m evals.grade_by_hand baseline   # corregir 6 informes a mano
.venv/bin/python -m evals.grade baseline jev       # puntuar con el juez; usa OPENROUTER_API_KEY de .env
.venv/bin/python -m evals.results baseline         # tabla de resultados
```

## Continuar en otro equipo

Requisitos: Git y acceso al repositorio. Para trabajar con Claude Code, ábrelo en la raíz: `CLAUDE.md` carga las reglas y el estado del proyecto.

```sh
gh repo clone YoelRuso/faro
cd faro
claude
```
