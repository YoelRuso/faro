# 0020. Decir en la causa a qué compras afecta

- Fecha: 2026-12-27
- Estado: descartada tras medirla. El agente vuelve a ser el de `ten-incidents`

## Contexto

En `ten-incidents`, `incident-10` acertó 2 de 5 ([decisión 0019](0019-tres-incidencias-hasta-diez.md)). Los tres informes que fallan no dicen en la causa que solo falla el producto 1, y dos ni siquiera usaron `failure_rate_by`, la herramienta que lo muestra.

El formato del informe solo pedía «qué falló, en una frase».

## Decisión

- La causa pasa a describirse como «qué falló y a qué compras afecta, en una frase». Para decirlo, el agente tiene que comprobarlo.
- Un solo intento. Con el resultado, sea el que sea, se cierra el componente 9.
- **Predicción de Joel, antes de medir:** `incident-10` acertará 4 de 5.

## Alternativas descartadas

- **Cerrar el componente sin cambiar nada:** dejaba un fallo conocido sin intentar arreglarlo.
- **Pedir expresamente el producto o la cantidad:** sería dar la pista de estas incidencias, no mejorar al agente.

## Consecuencias

`incident-08`, `incident-09` e `incident-10` dejan de ser una prueba limpia. La medición limpia es la de `ten-incidents`: 11 de 15.

## Resultado

Aciertos según el juez, sin corregir a mano:

| Experimento | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | Total | Coste medio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ten-incidents` | 5 | 4 | 3 | 5 | 5 | 4 | 5 | 5 | 4 | 2 | 42 de 50 | 0,0039 $ |
| `affected-purchases` | 5 | 2 | 0 | 4 | 5 | 1 | 5 | 5 | 5 | 3 | 35 de 50 | 0,0038 $ |

- **`incident-10` pasa de 2 a 3 de 5.** Joel predijo 4. Una diferencia de un informe no demuestra nada.
- **`incident-03` pasa de 3 a 0 de 5.** Cuatro informes ya no culpan a la carga del catálogo, sino a `checkout` o a `payments`, donde se ve el fallo.
- **`incident-02` pasa de 4 a 2 de 5.** Los tres informes que fallan nombran a `payments` antes que al banco.
- **`incident-06` pasa de 4 a 1 de 5**, pero tres de sus cuatro fallos tienen la única parte mal entre 0,4 y 0,5, y el cuarto en 0,39: es la parte menos fiable de la caída.

Explicación probable, sin comprobar: al pedir a qué compras afecta, el informe se centra en dónde se nota el fallo y no en dónde empieza.
