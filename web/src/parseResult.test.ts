import { expect, test } from "vitest";
import { investigations } from "./investigations";
import { formatCell, isFailure, parseResult } from "./parseResult";

const calls = investigations.flatMap((i) => i.steps.flatMap((s) => s.calls));

test("reads one object per line", () => {
  const result = parseResult('{"time": "a", "errors": 1}\n{"time": "b", "waiting": 2}');
  expect(result).toMatchObject({ kind: "table", columns: ["time", "errors", "waiting"] });
});

test("reads an object with a list", () => {
  const result = parseResult('{"summary": "Showing 1 of 9", "events": [{"level": "ERROR"}]}');
  expect(result).toMatchObject({ kind: "table", summary: "Showing 1 of 9", columns: ["level"] });
});

test("only shows as text the calls that failed", () => {
  for (const call of calls) {
    expect(parseResult(call.result).kind === "text").toBe(call.failed);
  }
});

test("formats times and marks failures", () => {
  expect(formatCell("2026-12-27T14:26:55.402+00:00", "2026-12-27")).toBe("14:26:55");
  expect(formatCell("2026-12-24T14:24:29.355+00:00", "2026-12-27")).toBe("24/12 14:24:29");
  expect(isFailure("errors", 0)).toBe(false);
  expect(isFailure("level", "ERROR")).toBe(true);
});
