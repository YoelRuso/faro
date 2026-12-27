/** The end of each story: a short version, in Spanish, of the agent's report.

    Written by hand, because the reports are long and in English. The original
    is always one click away. */

import type { Suspect } from "./story";

type Conclusion = {
  culprit: Suspect;
  cause: string;
  /** Goes after «Faro recomienda». */
  advice: string;
  /** What the report got wrong or left out. */
  missing?: string;
};

const shortTimeout: Conclusion = {
  culprit: "checkout",
  cause: "La versión nueva de Compras no espera lo suficiente a Inventario",
  advice: "volver a la versión anterior de Compras",
};

export const conclusions: Record<string, Conclusion> = {
  "incident-01": {
    culprit: "inventory",
    cause: "La versión nueva de Inventario se queda sin conexiones a la base de datos",
    advice: "volver a la versión anterior de Inventario",
  },
  "incident-02": {
    culprit: "bank",
    cause: "El banco tarda 30 segundos en responder",
    advice: "avisar al banco y no pedir a los clientes que reintenten",
  },
  "incident-03": {
    culprit: "inventory",
    cause: "Una actualización del catálogo dejó dos productos con precio negativo",
    advice: "corregir los precios de esos dos productos",
  },
  "incident-04": {
    culprit: "payments",
    cause: "La versión nueva de Pagos rechaza cobros correctos",
    advice: "volver a la versión anterior de Pagos",
    missing: "Le faltó ver que solo rechaza los importes altos",
  },
  "incident-05": {
    culprit: "payments",
    cause: "La versión nueva de Pagos busca el banco en una dirección que no existe",
    advice: "volver a la versión anterior de Pagos",
  },
  "incident-06": {
    culprit: "database",
    cause: "La base de datos ha dejado de responder",
    advice: "copiar el disco y después arrancarla de nuevo",
  },
  "incident-07": {
    culprit: "bank",
    cause: "El banco rechaza todos los cobros",
    advice: "avisar al banco con prioridad máxima",
  },
  "incident-08": shortTimeout,
  "incident-08-order": shortTimeout,
  "incident-09": {
    culprit: "database",
    cause: "La base de datos solo deja leer, no guardar",
    advice: "comprobar que no hay una mudanza en marcha y quitar el modo de solo lectura",
  },
  "incident-10": {
    culprit: "inventory",
    cause: "Un recuento atascado tiene bloqueado el producto 1",
    advice: "parar el recuento",
  },
};
