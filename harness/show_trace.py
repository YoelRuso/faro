"""Shows a trace in the terminal.

    python -m harness.show_trace                      the most recent one
    python -m harness.show_trace traces/<file>        a specific one
    python -m harness.show_trace traces/<file> --full with complete results
"""

import json
import sys
from pathlib import Path

from harness.runner import TRACES
from harness.trace import read_trace

SHORT = 160


def shorten(text: str, full: bool) -> str:
    if full or len(text) <= SHORT:
        return text
    return f"{text[:SHORT]}... ({len(text)} characters)"


def describe(event: dict, full: bool) -> str:
    match event["event"]:
        case "start":
            return f"{event['incident']} · {event['model']} · effort {event['effort']}"
        case "model_answer":
            header = (
                f"\nStep {event['step']} · {event['duration_ms'] / 1000:.1f} s"
                f" · {event['input_tokens']} tokens in, {event['output_tokens']} out"
                f" · {event['cost_dollars']:.4f} dollars · {event['stop_reason']}"
            )
            texts = [b["text"] for b in event["content"] if b["type"] == "text"]
            return "\n".join([header, *(f"  says: {shorten(t, full)}" for t in texts)])
        case "tool_result":
            mark = "FAILED " if event["failed"] else ""
            arguments = json.dumps(event["arguments"])
            return (
                f"  {event['name']} {arguments}\n"
                f"    {mark}{shorten(event['result'], full)}"
            )
        case "end":
            cost = f"{event['cost_dollars']:.4f} dollars"
            return f"\n{event['status']} {event['reason']} · {cost}"
        case "crash":
            return f"\nCRASHED: {event['error']}"
        case unknown:
            return f"  {unknown}"


def main(arguments: list[str]) -> None:
    full = "--full" in arguments
    files = [Path(a) for a in arguments if a != "--full"]
    if not files:
        files = sorted(TRACES.glob("*.jsonl"))[-1:]
    if not files:
        sys.exit("There are no traces yet")
    for event in read_trace(files[0]):
        print(describe(event, full))


if __name__ == "__main__":
    main(sys.argv[1:])
