/** Turns a saved trace, one JSON event per line, into what the screen shows. */

export type ToolCall = {
  name: string;
  arguments: Record<string, unknown>;
  result: string;
  failed: boolean;
};

/** One answer of the model, with the tools it asked for. */
export type Step = { number: number; calls: ToolCall[] };

export type Report = {
  culprit: string;
  cause: string;
  evidence: string[];
  runbook: string;
  recommended_action: string;
};

export type Investigation = {
  incident: string;
  alert: { time: string; service: string; message: string };
  model: string;
  steps: Step[];
  report: Report;
  seconds: number;
  costDollars: number;
};

type TraceEvent = { time: string } & (
  | { event: "start"; incident: string; alert: string; model: string }
  | { event: "model_answer"; step: number }
  | ({ event: "tool_result" } & ToolCall)
  | { event: "end"; status: string; report: Report | null; cost_dollars: number }
);

export function parseTrace(text: string): Investigation {
  const events = text
    .trim()
    .split("\n")
    .map((line) => JSON.parse(line) as TraceEvent);
  const start = events[0];
  const end = events.at(-1);
  if (start?.event !== "start" || end?.event !== "end" || !end.report) {
    throw new Error("The trace is not a finished investigation");
  }

  const steps: Step[] = [];
  for (const event of events) {
    if (event.event === "model_answer") {
      steps.push({ number: event.step, calls: [] });
    } else if (event.event === "tool_result") {
      // The results come right after the answer that asked for them.
      const { name, arguments: args, result, failed } = event;
      steps.at(-1)?.calls.push({ name, arguments: args, result, failed });
    }
  }

  return {
    incident: start.incident,
    alert: JSON.parse(start.alert),
    model: start.model,
    steps,
    report: end.report,
    seconds: (Date.parse(end.time) - Date.parse(start.time)) / 1000,
    costDollars: end.cost_dollars,
  };
}
