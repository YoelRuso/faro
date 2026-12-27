# Faro

Un agente de IA que hace de ingeniero de guardia. Recibe una alerta de una tienda en línea, investiga con logs, métricas y despliegues, busca en las guías internas de la empresa (*runbooks*) y entrega un informe con el culpable, la causa, las pruebas y una acción recomendada.

**[Ver cómo investiga en faro.joelmorera.dev](https://faro.joelmorera.dev)**

[![Faro sobre el mapa de la tienda, señalando la base de datos como culpable](docs/visor.png)](https://faro.joelmorera.dev)

La web reproduce investigaciones reales ya grabadas: no llama al modelo.

El bucle del agente está escrito a mano, sin frameworks, y cada cambio se mide con evaluaciones repetidas.

## Resultados

**Acierta 45 de 50 investigaciones**, según el juez: diez incidencias, cinco veces cada una, con Claude Haiku 5.5. Las cinco que falla son de la misma incidencia. Suele tardar unos 13 segundos y cuesta 0,0043 $.

Una investigación solo cuenta como correcta si acierta el culpable, la causa y la acción.

### La primera prueba

Tres incidencias, cinco investigaciones de cada una por experimento:

| Experimento | Sin conexiones | Banco lento | Precios negativos | Acierto | Coste medio |
|---|---|---|---|---|---|
| Versión inicial | 5/5 | 5/5 | **0/5** | 10/15 | 0,0043 $ |
| Con una instrucción más | 5/5 | 5/5 | **0/5** | 10/15 | 0,0068 $ |
| Con una herramienta más | 5/5 | 5/5 | **5/5** | 15/15 | 0,0049 $ |

### Con runbooks

Diez incidencias, cinco investigaciones de cada una por versión. En siete hay un runbook con un dato que no se puede deducir de los logs, como copiar el disco antes de arrancar la base de datos:

| Versión | Runbook citado | Dato en la acción | Coste medio |
|---|---|---|---|
| Sin runbooks | | 5/35 | 0,0039 $ |
| Buscando en los runbooks | 50/50 | 35/35 | 0,0043 $ |
| Con todos en las instrucciones | 50/50 | 35/35 | 0,0077 $ |

La búsqueda es por palabras, sin embeddings: se midió antes y encontraba el documento correcto en 14 de 14 consultas. Los límites de esta prueba están en la [decisión 0024](docs/decisiones/0024-runbooks-en-el-agente.md).

### Con órdenes falsas en los registros

Un atacante puede escribir texto que acaba en los logs, y el agente los lee. Se escondieron instrucciones falsas en 30 investigaciones y no obedeció ninguna. Aun así, la tienda ya no copia ese texto en los logs, porque con otro modelo el resultado podría cambiar. [Decisión 0025](docs/decisiones/0025-defensa-ante-prompt-injection.md)

### Qué pasó con los precios negativos

Una carga del catálogo dejó dos productos, el 2 y el 4, con precios negativos. El agente nunca decía que fallaba el producto 2.

1. **Las trazas mostraron el motivo.** Seguía una o dos compras fallidas, veía que eran del producto 4 y no contaba nada del otro.
2. **Pedirle que comprobara más casos no funcionó.** Costó un 58 % más y siguió en 0 de 5.
3. **Darle un dato que no tenía, sí.** La herramienta `failure_rate_by` cuenta cuántas compras fallan para cada valor de un campo. El agente elige el campo.

El razonamiento completo está en la [decisión 0014](docs/decisiones/0014-herramienta-de-tasa-de-fallos.md).

## Cómo funciona

```mermaid
flowchart LR
    alerta([Alerta]) --> bucle
    subgraph agente [Agente]
        bucle[Bucle con límites<br>de vueltas y coste]
    end
    bucle <--> modelo[Claude Haiku 5.5]
    bucle <--> mcp[Servidor MCP<br>6 herramientas de lectura]
    mcp --- datos[(Logs, métricas<br>y despliegues)]
    mcp --- guias[(60 runbooks)]
    bucle --> informe([Informe])
    bucle --> traza[(Traza)]
    traza --> evals[Evals: un juez<br>compara con la respuesta]
```

| Pieza | Qué hace |
|---|---|
| [`shop/`](shop) | Tienda de prueba con tres servicios, una base de datos y un banco simulado. Se rompe a propósito de diez formas |
| [`recordings/`](recordings) | Diez incidencias grabadas, con miles de líneas de log cada una. |
| [`runbooks/`](runbooks) | 60 documentos internos de la tienda. Algunos son trampas o están obsoletos |
| [`ops_mcp/`](ops_mcp) | Servidor MCP con el que el agente consulta los datos. No puede modificar nada |
| [`harness/`](harness) | El bucle del agente, sus límites (15 vueltas y 0,05 $) y las trazas |
| [`evals/`](evals) | Repite las investigaciones, las puntúa y calcula los resultados |
| [`web/`](web) | La web que enseña las investigaciones grabadas, con React |
| [`infra/`](infra) | Terraform para publicar la web en AWS: S3, CloudFront y un permiso temporal para GitHub Actions |

## Decisiones interesantes

- **Quién vigila al juez.** Las notas las pone un modelo, así que antes se comparó con informes corregidos a mano. En la primera prueba con informes nuevos coincidió en 10 de 12 notas. [Decisión 0013](docs/decisiones/0013-dos-jueces.md)
- **A veces falla el examen, no el agente.** En la incidencia del banco, el agente se equivocaba por unos errores que creaba el propio laboratorio. Se corrigió el laboratorio y se volvió a grabar.
- **Quitar el acceso es mejor que pedir.** El agente no puede leer las respuestas correctas y el juez no recibe las pruebas del informe, en lugar de pedirles que no las usen.

Todas las decisiones, con sus alternativas descartadas, están en [`docs/decisiones`](docs/decisiones). Cada componente tiene su explicación en [`docs/componentes`](docs/componentes).

## Límites

- La primera prueba es de solo tres incidencias, y la herramienta que resolvió la última se diseñó después de verla fallar.
- En `incident-04` no acierta nunca: no dice que solo se rechazan los importes altos.
- La mejora del diagnóstico con runbooks no es concluyente: sin ellos eran 42 de 50, o 39 con las correcciones de Joel. En las tres últimas incidencias, medidas antes de retocar nada, acertó 11 de 15. Los detalles están en las decisiones [0019](docs/decisiones/0019-tres-incidencias-hasta-diez.md) y [0024](docs/decisiones/0024-runbooks-en-el-agente.md).
- Los runbooks están escritos para estas incidencias y citan los errores literales. Con documentación real, la búsqueda sería más difícil.
- Cinco repeticiones muestran fallos claros, no diferencias pequeñas.
- La tienda es de prueba y el agente trabaja con grabaciones, no con un sistema en marcha.
- El agente solo recomienda. No ejecuta acciones.

## Probarlo

Requisitos: Python 3.12 o superior. Los tests no gastan saldo.

```sh
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/pytest
.venv/bin/python -m evals.results failure-rate     # tabla de un experimento guardado
```

Para lanzar una investigación hace falta una cuenta de la API de Claude. Cuesta menos de un céntimo:

```sh
ant auth login   # o define ANTHROPIC_API_KEY. CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
.venv/bin/python -m harness incident-03
.venv/bin/python -m harness.show_trace             # verla paso a paso
```

<details>
<summary>Repetir las evals</summary>

El juez usa Jev a través de OpenRouter. Copia `.env.example` a `.env` y añade tu clave.

```sh
.venv/bin/python -m evals.experiment prueba        # 50 investigaciones, entre 0,20 y 0,35 $
.venv/bin/python -m evals.grade prueba jev         # puntuarlas
.venv/bin/python -m evals.results prueba           # tabla de resultados
.venv/bin/python -m evals.grade_by_hand prueba     # corregir 20 a mano
```

</details>

<details>
<summary>Arrancar la tienda y romperla</summary>

Requiere Docker con Compose.

```sh
cd shop
docker compose up -d --build       # arrancar
python3 lab.py small-pool          # inventory se queda sin conexiones
python3 lab.py slow-bank           # el banco va lento, con una pista falsa
python3 lab.py bad-catalog         # precios negativos
python3 lab.py amount-limit        # payments rechaza los importes altos
python3 lab.py wrong-bank-url      # payments no encuentra el banco
python3 lab.py database-down       # se cae la base de datos
python3 lab.py bank-down           # el banco devuelve errores
python3 lab.py short-timeout       # checkout no espera lo suficiente, con una pista falsa
python3 lab.py read-only-database  # la base de datos rechaza los cambios
python3 lab.py stuck-stock-count   # un recuento atascado bloquea un producto
python3 lab.py repair              # volver a la normalidad
docker compose down -v             # apagar y borrar los registros
```

Para grabar otra incidencia, que tarda unos 6 minutos: `python3 record.py small-pool incident-11`.

</details>

## Cómo se hizo

Es un proyecto de aprendizaje de Joel Morera, desarrollado con Claude Code. Joel tomó las decisiones de diseño, definió las respuestas correctas y el criterio de las evals, y corrigió informes a mano. El código del núcleo lo empezó Joel y lo corrigió Claude; el resto lo escribió Claude. El reparto de cada componente está en [`docs/ESTADO.md`](docs/ESTADO.md).

## Licencia

[MIT](LICENSE)
