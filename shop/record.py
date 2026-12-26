"""Records an incident: runs a clean shop, breaks it and saves what it wrote.

    python3 record.py <fault> <name>
    python3 record.py small-pool incident-01

The name must not reveal the fault, because the agent may see it.
"""

import gzip
import json
import os
import sys
import tempfile
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

import lab

RECORDINGS = Path(__file__).parent.parent / "recordings"

WARM_UP_SECONDS = 20  # start-up errors happen here and are thrown away
HEALTHY_SECONDS = 120
BROKEN_SECONDS = 180
ALERT_ERROR_RATE = 0.20


def read_events(file: Path) -> list[dict]:
    return [json.loads(line) for line in file.read_text().splitlines()]


def save_events(file: Path, events: list[dict]) -> None:
    text = "".join(json.dumps(event) + "\n" for event in events)
    # mtime=0 makes the same content always produce the same file.
    file.write_bytes(gzip.compress(text.encode(), mtime=0))


def age_first_deployments(deployments: list[dict], start: datetime) -> None:
    """Move the initial deployments to three days earlier.

    They really happen when the recording starts. Left as they are, all the
    services would look freshly deployed just before every incident.
    """
    for deployment in deployments:
        moment = datetime.fromisoformat(deployment["time"])
        if moment < start:
            earlier = moment - timedelta(days=3)
            deployment["time"] = earlier.isoformat(timespec="milliseconds")


def build_alert(metrics: list[dict]) -> dict:
    """Fire after two checkout summaries in a row with too many errors."""
    previous_was_bad = False
    for metric in metrics:
        if metric["service"] != "checkout" or not metric["requests"]:
            continue
        error_rate = metric["errors"] / metric["requests"]
        is_bad = error_rate > ALERT_ERROR_RATE
        if is_bad and previous_was_bad:
            message = f"{error_rate:.0%} of requests are failing"
            return {"time": metric["time"], "service": "checkout", "message": message}
        previous_was_bad = is_bad
    raise RuntimeError("The fault did not trigger the alert")


def run_incident(fault: str, data: Path) -> datetime:
    """Run the whole incident, copy its files to `data` and return its start."""
    lab.compose("up", "-d", "--build")
    time.sleep(WARM_UP_SECONDS)
    empty_files = ": > /data/logs.jsonl; : > /data/metrics.jsonl"
    lab.compose("exec", "-T", "checkout", "sh", "-c", empty_files)
    start = datetime.now(UTC)

    # The slow-bank fault spends its first seconds on the false clue.
    lead = lab.DECOY_LEAD_SECONDS if fault == "slow-bank" else 0
    time.sleep(HEALTHY_SECONDS - lead)
    lab.ACTIONS[fault]()
    time.sleep(BROKEN_SECONDS)

    lab.compose("cp", "checkout:/data/.", str(data))
    return start


def record(fault: str, name: str) -> None:
    # Its own project and a random free port keep it apart from your shop.
    os.environ["COMPOSE_PROJECT_NAME"] = f"shop-{name}"
    os.environ["CHECKOUT_PORT"] = "0"

    with tempfile.TemporaryDirectory() as folder:
        data = Path(folder)
        try:
            start = run_incident(fault, data)
        finally:
            lab.compose("down", "-v", "--rmi", "local", "-t", "1")

        logs = read_events(data / "logs.jsonl")
        metrics = read_events(data / "metrics.jsonl")
        deployments = read_events(data / "deployments.jsonl")

    age_first_deployments(deployments, start)
    alert = build_alert(metrics)

    target = RECORDINGS / name
    target.mkdir(parents=True, exist_ok=True)
    save_events(target / "logs.jsonl.gz", logs)
    save_events(target / "metrics.jsonl.gz", metrics)
    save_events(target / "deployments.jsonl.gz", deployments)
    (target / "alert.json").write_text(json.dumps(alert, indent=2) + "\n")
    print(f"Saved {target.name}: {len(logs)} log lines")


if __name__ == "__main__":
    faults = lab.ACTIONS.keys() - {"repair"}
    if len(sys.argv) != 3 or sys.argv[1] not in faults:
        sys.exit(__doc__)
    record(sys.argv[1], sys.argv[2])
