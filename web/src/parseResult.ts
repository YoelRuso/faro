/** Turns the text that a tool returned into something that can be drawn. */

type Row = Record<string, unknown>;

export type ParsedResult =
  | { kind: "table"; summary: string; columns: string[]; rows: Row[] }
  | { kind: "documents"; summary: string; documents: { name: string; text: string }[] }
  | { kind: "text"; text: string };

export function parseResult(text: string): ParsedResult {
  try {
    // Some tools return one JSON object per line, and others a single one.
    const lines = text.trim().split("\n").map((line) => JSON.parse(line) as Row);
    const first = lines[0]!;
    if (Array.isArray(first.runbooks)) {
      return { kind: "documents", summary: String(first.summary), documents: first.runbooks };
    }
    const list = Object.values(first).find(Array.isArray) as Row[] | undefined;
    const rows = list ?? lines;
    const columns = [...new Set(rows.flatMap((row) => Object.keys(row)))];
    return { kind: "table", summary: String(first.summary ?? ""), columns, rows };
  } catch {
    return { kind: "text", text }; // for example, the error of a rejected call
  }
}

const TIME = /^\d{4}-(\d\d)-(\d\d)T(\d\d:\d\d:\d\d)/;

/** Shows the date only if it is not the day of the incident. */
export function formatCell(value: unknown, day: string): string {
  if (value === undefined || value === null) return "";
  const text = String(value);
  const time = text.match(TIME);
  if (!time) return text;
  return text.startsWith(day) ? time[3]! : `${time[2]}/${time[1]} ${time[3]}`;
}

/** Tells whether a cell counts failures, so the screen can mark it. */
export function isFailure(column: string, value: unknown): boolean {
  if (column === "level") return value === "ERROR";
  return ["errors", "failed", "failure_rate"].includes(column) && Number(value) > 0;
}
