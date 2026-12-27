import { expect, test } from "vitest";
import { getDistances, getRoute, getStops, type Place, tall, wide } from "./layouts";

test("finds the way between any two places", () => {
  for (const layout of [wide, tall]) {
    const places = Object.keys(layout.places) as Place[];
    for (const from of places) {
      for (const to of places) {
        const route = getRoute(layout, from, to);
        expect(route[0]).toBe(from);
        expect(route.at(-1)).toBe(to);
      }
    }
  }
});

test("goes through the places in between", () => {
  expect(getRoute(wide, "database", "bank")).toEqual(["database", "inventory", "checkout", "payments", "bank"]);
  expect(getRoute(wide, "runbooks", "checkout")).toEqual(["runbooks", "logs", "changes", "checkout"]);
});

test("walks along the line and ends on top of the place", () => {
  const stops = getStops(wide, ["changes", "logs"]);
  expect(stops.map((stop) => [stop.x, stop.onTop])).toEqual([
    [620, true],
    [660, false],
    [720, false],
    [760, true],
  ]);
  expect(getDistances(stops)).toEqual([0, 40, 100, 140]);
  expect(getStops(wide, ["logs"])).toHaveLength(1);
});
