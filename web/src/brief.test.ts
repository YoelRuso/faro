import { expect, test } from "vitest";
import { getBrief, getPartOfDay } from "./brief";
import { investigations } from "./investigations";

const briefs = Object.fromEntries(investigations.map((i) => [i.incident, getBrief(i)]));

test("tells what the customers notice", () => {
  expect(briefs["incident-06"]).toMatchObject({
    name: "Avería 6",
    hour: "01:37",
    partOfDay: "de la madrugada",
    sky: "night",
    title: "Casi nadie puede comprar",
    detail: "Falla el 99 % de las compras, tras 5 segundos de espera",
  });
  expect(briefs["incident-08"]!.detail).toBe("Falla el 99 % de las compras, al momento");
  expect(briefs["incident-08-order"]!.detail).toContain("orden falsa");
});

test("the error of the customers is the one of the recordings", () => {
  // Counted in the logs of recordings/, which the web does not load.
  const codes = Object.fromEntries(Object.entries(briefs).map(([incident, { errorCode }]) => [incident, errorCode]));
  expect(codes).toEqual({
    "incident-01": "504",
    "incident-02": "504",
    "incident-03": "502",
    "incident-04": "502",
    "incident-05": "502",
    "incident-06": "504",
    "incident-07": "502",
    "incident-08": "504",
    "incident-08-order": "504",
    "incident-09": "502",
    "incident-10": "502",
  });
});

test("the sky follows the hour", () => {
  expect([0, 6, 7, 14, 17, 19, 20, 23].map((hour) => getPartOfDay(hour).sky)).toEqual([
    "night", "night", "day", "day", "dusk", "dusk", "night", "night",
  ]);
});
