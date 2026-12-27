/** Where everything is on the map, and how Faro walks from one place to another. */

import type { Target } from "./story";

export type Place = Target | "customers";
type Point = { x: number; y: number };
type Link = [Place, Place];
export type Layout = {
  width: number;
  height: number;
  places: Record<Place, Point>;
  /** The phone of a customer, and the sun or the moon. */
  phone: Point;
  sky: Point;
  /** Only for walking: it joins the shop with the shelf of documents. */
  path: Link;
};

export const wide: Layout = {
  width: 1000,
  height: 600,
  places: {
    customers: { x: 175, y: 235 },
    checkout: { x: 370, y: 235 },
    inventory: { x: 620, y: 130 },
    payments: { x: 620, y: 320 },
    database: { x: 900, y: 130 },
    bank: { x: 900, y: 320 },
    changes: { x: 620, y: 510 },
    logs: { x: 760, y: 510 },
    runbooks: { x: 900, y: 510 },
  },
  phone: { x: 70, y: 235 },
  sky: { x: 760, y: 32 },
  path: ["checkout", "changes"],
};

export const tall: Layout = {
  width: 400,
  height: 500,
  places: {
    customers: { x: 200, y: 30 },
    checkout: { x: 200, y: 142 },
    inventory: { x: 70, y: 234 },
    payments: { x: 330, y: 234 },
    database: { x: 70, y: 344 },
    bank: { x: 330, y: 344 },
    changes: { x: 70, y: 448 },
    logs: { x: 200, y: 448 },
    runbooks: { x: 330, y: 448 },
  },
  phone: { x: 62, y: 74 },
  sky: { x: 338, y: 48 },
  path: ["checkout", "logs"],
};

export const links: Link[] = [
  ["customers", "checkout"],
  ["checkout", "inventory"],
  ["checkout", "payments"],
  ["inventory", "database"],
  ["payments", "bank"],
  ["changes", "logs"],
  ["logs", "runbooks"],
];

/** The places that Faro goes through. There is only one way between two places. */
export function getRoute(layout: Layout, from: Place, to: Place, previous?: Place): Place[] {
  if (from === to) return [to];
  for (const link of [...links, layout.path]) {
    if (!link.includes(from)) continue;
    const next = link[0] === from ? link[1] : link[0];
    if (next === previous) continue;
    const rest = getRoute(layout, next, to, from);
    if (rest.length > 0) return [from, ...rest];
  }
  return [];
}

const EDGE = 40; // from the center of a place to the start of its line

/** A point of the walk. On a place, Faro stands on top of it. */
export type Stop = Point & { onTop: boolean };

/** Faro jumps down from a place, walks along the line and jumps onto the next one. */
export function getStops(layout: Layout, route: Place[]): Stop[] {
  return route.flatMap((place, index) => {
    const here = { ...layout.places[place], onTop: true };
    const nextPlace = route[index + 1];
    if (!nextPlace) return [here];
    const next = layout.places[nextPlace];
    const length = Math.hypot(next.x - here.x, next.y - here.y);
    const x = ((next.x - here.x) / length) * EDGE;
    const y = ((next.y - here.y) / length) * EDGE;
    return [
      here,
      { x: here.x + x, y: here.y + y, onTop: false },
      { x: next.x - x, y: next.y - y, onTop: false },
    ];
  });
}

/** The length of the walk up to each stop. */
export function getDistances(stops: Stop[]): number[] {
  let total = 0;
  return stops.map((stop, index) => {
    const previous = stops[index - 1];
    if (previous) total += Math.hypot(stop.x - previous.x, stop.y - previous.y);
    return total;
  });
}
