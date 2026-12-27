# Faro

Un agente de IA que hace de ingeniero de guardia. Recibe una alerta de una tienda en línea, investiga con logs, métricas y despliegues, y entrega un informe con el culpable, la causa, las pruebas y una acción recomendada.

El bucle del agente está escrito a mano, sin frameworks, y cada cambio se mide con evaluaciones repetidas.

## Resultados

Tres incidencias, cinco investigaciones de cada una por experimento, con Claude Haiku 5.5:

| Experimento | Sin conexiones | Banco lento | Precios negativos | Acierto | Coste medio |
|---|---|---|---|---|---|
| Versión inicial | 5/5 | 5/5 | **0/5** | 10/15 | 0,0043 $ |
| Con una instrucción más | 5/5 | 5/5 | **0/5** | 10/15 | 0,0068 $ |
| Con una herramienta más | 5/5 | 5/5 | **5/5** | 15/15 | 0,0049 $ |

Una investigación solo cuenta como correcta si acierta el culpable, la causa y la acción. Suelen tardar unos 15 segundos.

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
    bucle <--> mcp[Servidor MCP<br>5 herramientas de lectura]
    mcp --- datos[(Logs, métricas<br>y despliegues)]
    bucle --> informe([Informe])
    bucle --> traza[(Traza)]
    traza --> evals[Evals: un juez<br>compara con la respuesta]
```

| Pieza | Qué hace |
|---|---|
| [`shop/`](shop) | Tienda de prueba con tres servicios, una base de datos y un banco simulado. Se rompe a propósito de diez formas |
| [`recordings/`](recordings) | Diez incidencias grabadas, con miles de líneas de log cada una. |
| [`ops_mcp/`](ops_mcp) | Servidor MCP con el que el agente consulta los datos. No puede modificar nada |
| [`harness/`](harness) | El bucle del agente, sus límites (15 vueltas y 0,05 $) y las trazas |
| [`evals/`](evals) | Repite las investigaciones, las puntúa y calcula los resultados |

## Decisiones interesantes

- **Quién vigila al juez.** Las notas las pone un modelo, así que antes se comparó con informes corregidos a mano. En la primera prueba con informes nuevos coincidió en 10 de 12 notas. [Decisión 0013](docs/decisiones/0013-dos-jueces.md)
- **A veces falla el examen, no el agente.** En la incidencia del banco, el agente se equivocaba por unos errores que creaba el propio laboratorio. Se corrigió el laboratorio y se volvió a grabar.
- **Quitar el acceso es mejor que pedir.** El agente no puede leer las respuestas correctas y el juez no recibe las pruebas del informe, en lugar de pedirles que no las usen.

Todas las decisiones, con sus alternativas descartadas, están en [`docs/decisiones`](docs/decisiones). Cada componente tiene su explicación en [`docs/componentes`](docs/componentes).

## Límites

- Los resultados de la tabla son de solo tres incidencias, y la herramienta que resolvió la última se diseñó después de verla fallar. Con cuatro incidencias nuevas, el agente acierta 31 de 35, según el juez y sin corregir aún a mano, después de varios arreglos hechos al verlas fallar. En la primera medición, sin arreglos, fueron 25 de 35. Los detalles están en las decisiones [0017](docs/decisiones/0017-campos-comparables-y-reconexiones.md) y [0018](docs/decisiones/0018-describir-al-culpable.md).
- Cinco repeticiones muestran fallos claros, no diferencias pequeñas.
- La tienda es de prueba y el agente trabaja con grabaciones, no con un sistema en marcha.
- El agente solo recomienda. No ejecuta acciones ni consulta documentación interna.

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
