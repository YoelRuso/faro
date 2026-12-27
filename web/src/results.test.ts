import { expect, test } from "vitest";
import instruction from "../../experiments/check-cases/grades_jev.json";
import tool from "../../experiments/failure-rate/grades_jev.json";
import current from "../../experiments/with-search/grades_jev.json";
import { attempts, ATTEMPTS, DIAGNOSES, MEAN_DOLLARS, MEAN_SECONDS } from "./results";
import { parseTrace } from "./trace";

type Grades = Record<string, Record<"culprit" | "cause" | "action", { correct: boolean }>>;

/** How many investigations have the three parts right. */
function count(grades: Grades, incident = "") {
  const runs = Object.entries(grades).filter(([run]) => run.startsWith(incident));
  const correct = runs.filter(([, { culprit, cause, action }]) => culprit.correct && cause.correct && action.correct);
  return { correct: correct.length, total: runs.length };
}

test("the numbers of the end are the ones of the experiments", () => {
  expect(count(instruction, "incident-03")).toEqual({ correct: attempts[0]!.correct, total: ATTEMPTS });
  expect(count(tool, "incident-03")).toEqual({ correct: attempts[1]!.correct, total: ATTEMPTS });
  expect(count(current)).toEqual(DIAGNOSES);
});

test("the time and the cost are the means of all the investigations", () => {
  const files = import.meta.glob<string>("../../experiments/with-search/*.jsonl", {
    query: "?raw",
    import: "default",
    eager: true,
  });
  const traces = Object.values(files).map(parseTrace);
  expect(traces).toHaveLength(DIAGNOSES.total);
  const mean = (values: number[]) => values.reduce((sum, value) => sum + value) / values.length;
  expect(Math.round(mean(traces.map(({ seconds }) => seconds)))).toBe(MEAN_SECONDS);
  expect(mean(traces.map(({ costDollars }) => costDollars))).toBeCloseTo(MEAN_DOLLARS, 4);
});
