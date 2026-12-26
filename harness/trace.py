"""Records everything that happens in an investigation, one event per line."""

import json
from datetime import UTC, datetime
from pathlib import Path


class Trace:
    """Keeps the events in memory and, if it has a file, also writes them there.

    Each event is written at once, so nothing is lost if the program crashes.
    """

    def __init__(self, file: Path | None = None):
        self.file = file
        self.events: list[dict] = []
        if file:
            file.parent.mkdir(parents=True, exist_ok=True)

    def record(self, event: str, **fields) -> None:
        now = datetime.now(UTC).isoformat(timespec="milliseconds")
        entry = {"time": now, "event": event, **fields}
        self.events.append(entry)
        if self.file:
            with self.file.open("a") as output:
                output.write(json.dumps(entry, ensure_ascii=False) + "\n")


def read_trace(file: Path) -> list[dict]:
    return [json.loads(line) for line in file.read_text().splitlines()]
