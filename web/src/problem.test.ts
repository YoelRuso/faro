import { expect, test } from "vitest";
import { investigations } from "./investigations";
import { between, FARO_SECONDS, formatMinutes, getMoment, INCIDENT, READING_MINUTES } from "./problem";

test("changes the scene while the section passes", () => {
  // 1000 of screen, and 5000 more to scroll: one scene every 1000.
  expect(getMoment(-300, 6000, 1000)).toEqual({ scene: 0, progress: 0 });
  expect(getMoment(2500, 6000, 1000)).toEqual({ scene: 2, progress: 0.5 });
  expect(getMoment(5000, 6000, 1000)).toEqual({ scene: 4, progress: 1 });
  expect(getMoment(9000, 6000, 1000)).toEqual({ scene: 4, progress: 1 });
});

test("the numbers of the texts are the real ones", () => {
  const first = investigations.find((i) => i.incident === INCIDENT)!;
  expect(Math.round(first.seconds)).toBe(FARO_SECONDS);
  expect(formatMinutes(READING_MINUTES)).toBe("5 h 54 min");
});

test("limits the values", () => {
  expect(between(0.1, 0.2, 0.6)).toBe(0);
  expect(between(0.4, 0.2, 0.6)).toBeCloseTo(0.5);
  expect(between(0.9, 0.2, 0.6)).toBe(1);
});
