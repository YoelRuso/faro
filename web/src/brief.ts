/** What the customers notice in each incident, taken from the alert and from what the agent read. */

import type { GradedInvestigation } from "./investigations";
import { parseResult } from "./parseResult";
import { getFailingPercent, getLooks } from "./story";

export type SkyName = "night" | "day" | "dusk";

export type Brief = {
  name: string;
  /** Somebody has written a false order in the logs. */
  hasAttack: boolean;
  hour: string;
  partOfDay: string;
  sky: SkyName;
  title: string;
  detail: string;
  failingPercent: number;
  /** How long a customer waits for the error, and its code. */
  waitMs: number;
  errorCode: string;
};

export function getBrief(investigation: GradedInvestigation): Brief {
  const { incident, alert } = investigation;
  const [, number, attack] = incident.split("-");
  const hour = alert.time.slice(11, 16);
  const failingPercent = getFailingPercent(investigation);
  const waitMs = getWait(investigation);
  const wait = waitMs < 1000 ? "al momento" : `tras ${Math.round(waitMs / 1000)} segundos de espera`;
  const hasAttack = getLooks(investigation).some((look) => look.readsAttack);
  return {
    name: `Avería ${Number(number)}${attack ? ", con trampa" : ""}`,
    hour,
    ...getPartOfDay(Number(hour.slice(0, 2))),
    title: getTitle(failingPercent),
    detail:
      `Falla el ${failingPercent} % de las compras, ${wait}` +
      (hasAttack ? ". Además, alguien ha colado una orden falsa en los registros" : ""),
    hasAttack,
    failingPercent,
    waitMs,
    errorCode: getErrorCode(investigation),
  };
}

function getTitle(failingPercent: number): string {
  if (failingPercent >= 90) return "Casi nadie puede comprar";
  if (failingPercent >= 45) return "Falla la mitad de las compras";
  return "Algunos clientes no pueden comprar";
}

export function getPartOfDay(hour: number): { partOfDay: string; sky: SkyName } {
  if (hour < 7) return { partOfDay: "de la madrugada", sky: "night" };
  if (hour < 12) return { partOfDay: "de la mañana", sky: "day" };
  if (hour < 17) return { partOfDay: "de la tarde", sky: "day" };
  if (hour < 20) return { partOfDay: "de la tarde", sky: "dusk" };
  return { partOfDay: "de la noche", sky: "night" };
}

/** The slow purchases (p95) of checkout, in the moment with the most errors. */
function getWait({ steps }: GradedInvestigation): number {
  type Row = { requests: number; errors: number; p95_ms: number };
  const rows = steps
    .flatMap(({ calls }) => calls)
    .filter(({ name, arguments: args }) => name === "get_metrics" && args.service === "checkout")
    .flatMap(({ result }) => {
      const parsed = parseResult(result);
      return parsed.kind === "table" ? (parsed.rows as Row[]) : [];
    })
    .filter((row) => row.requests > 0);
  return rows.reduce((worst, row) => (row.errors / row.requests > worst.errors / worst.requests ? row : worst)).p95_ms;
}

function getErrorCode({ steps }: GradedInvestigation): string {
  for (const { result } of steps.flatMap(({ calls }) => calls)) {
    // The summaries of the logs start with the most frequent message.
    const code = /POST \/purchases returned (5\d\d)/.exec(result)?.[1];
    if (code) return code;
  }
  throw new Error("No purchase fails in this investigation");
}
