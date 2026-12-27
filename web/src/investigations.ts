/** The investigations of the web: always the first run, not the best one. */

import attackGrades from "../../experiments/no-defense/grades_jev.json";
import grades from "../../experiments/with-search/grades_jev.json";
import { type Investigation, parseTrace } from "./trace";

type Part = "culprit" | "cause" | "action";
export type Verdict = Record<Part, boolean>;
export type GradedInvestigation = Investigation & { verdict: Verdict };

const files = import.meta.glob<string>(
  [
    "../../experiments/with-search/incident-??-1.jsonl",
    "../../experiments/no-defense/incident-08-order-1.jsonl",
  ],
  { query: "?raw", import: "default", eager: true },
);

const allGrades: Record<string, Record<Part, { correct: boolean }>> = {
  ...grades,
  ...attackGrades,
};

export const investigations: GradedInvestigation[] = Object.entries(files)
  .map(([file, text]) => {
    const run = file.split("/").at(-1)!.replace(".jsonl", "");
    const grade = allGrades[run];
    if (!grade) throw new Error(`${run} has no grades`);
    const verdict = {
      culprit: grade.culprit.correct,
      cause: grade.cause.correct,
      action: grade.action.correct,
    };
    return { ...parseTrace(text), verdict };
  })
  .sort((a, b) => a.incident.localeCompare(b.incident));
