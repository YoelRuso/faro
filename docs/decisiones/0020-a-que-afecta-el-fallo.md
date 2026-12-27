# 0020. Decir en la causa a qué compras afecta

- Fecha: 2026-12-27
- Estado: aprobada. Sin medir todavía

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
