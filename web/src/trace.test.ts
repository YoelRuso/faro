import { expect, test } from "vitest";
import { investigations } from "./investigations";
import { parseTrace } from "./trace";

const report = { culprit: "a", cause: "b", evidence: [], runbook: "none", recommended_action: "c" };
const start = {
  time: "2026-12-27T10:00:00.000+00:00",
  event: "start",
  incident: "incident-01",
  alert: '{"time": "t", "service": "checkout", "message": "failing"}',
  model: "m",
};
const answer = (step: number) => ({
  time: `2026-12-27T10:00:0${step}.000+00:00`,
  event: "model_answer",
  step,
});
const result = (name: string, failed = false) => ({
  time: "t",
  event: "tool_result",
  name,
  arguments: {},
  result: "ok",
  failed,
});
const end = {
  time: "2026-12-27T10:00:12.500+00:00",
  event: "end",
  status: "completed",
  report,
  cost_dollars: 0.004,
};
const toText = (events: object[]) => events.map((e) => JSON.stringify(e)).join("\n") + "\n";

test("groups the tools by the answer that asked for them", () => {
  const trace = parseTrace(
    toText([start, answer(1), result("x"), result("y", true), answer(2), result("z"), answer(3), end]),
  );
  expect(trace.steps.map((s) => s.calls.map((c) => c.name))).toEqual([["x", "y"], ["z"], []]);
  expect(trace.steps[0]?.calls[1]?.failed).toBe(true);
  expect(trace.alert.message).toBe("failing");
  expect(trace.steps.map((s) => s.answeredAt)).toEqual([1, 2, 3]);
  expect(trace.seconds).toBe(12.5);
});

test("rejects a trace without a report", () => {
  expect(() => parseTrace(toText([start, answer(1)]))).toThrow("not a finished");
  expect(() => parseTrace(toText([start, { ...end, report: null }]))).toThrow("not a finished");
});

test("loads the eleven real investigations", () => {
  expect(investigations).toHaveLength(11);
  expect(new Set(investigations.map((i) => i.incident)).size).toBe(11);
  for (const { steps, report } of investigations) {
    // The last answer is the report, so it asks for no tools.
    expect(steps.at(-1)?.calls).toEqual([]);
    expect(steps.slice(0, -1).every((s) => s.calls.length > 0)).toBe(true);
    expect(report.evidence.length).toBeGreaterThan(0);
  }
});

test("shows incident-04 as a failure", () => {
  const wrong = investigations.filter((i) => !Object.values(i.verdict).every(Boolean));
  expect(wrong.map((i) => i.incident)).toEqual(["incident-04"]);
});
