"""Loads a recorded incident and filters its events by time."""

import gzip
import json
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal

RECORDINGS = Path(__file__).parent.parent / "recordings"

Service = Literal["checkout", "inventory", "payments"]
Level = Literal["INFO", "WARNING", "ERROR"]


@dataclass
class Incident:
    logs: list[dict]
    metrics: list[dict]
    deployments: list[dict]


def read_events(file: Path) -> list[dict]:
    with gzip.open(file, "rt") as lines:
        return [json.loads(line) for line in lines]


def load_incident(name: str) -> Incident:
    folder = RECORDINGS / name
    return Incident(
        logs=read_events(folder / "logs.jsonl.gz"),
        metrics=read_events(folder / "metrics.jsonl.gz"),
        deployments=read_events(folder / "deployments.jsonl.gz"),
    )


def as_utc(moment: datetime) -> datetime:
    """Treat a time without a time zone as UTC, so it can be compared."""
    return moment if moment.tzinfo else moment.replace(tzinfo=UTC)


def in_interval(event: dict, start: datetime | None, end: datetime | None) -> bool:
    """Tell whether an event happened between start and end, both included.

    None means there is no limit on that side.
    """
    moment = datetime.fromisoformat(event["time"])
    if start and moment < as_utc(start):
        return False
    if end and moment > as_utc(end):
        return False
    return True
