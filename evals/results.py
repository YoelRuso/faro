"""Shows how well the agent did in an experiment.

    python -m evals.results baseline
"""

import json
import sys
from pathlib import Path

from evals.experiment import EXPERIMENTS, INCIDENTS
from harness.trace import read_trace

JUDGE = "jev"


def is_success(grades: dict) -> bool:
    """An investigation is right only if its three parts are right."""
    return (
        grades["culprit"]["correct"]
        and grades["cause"]["correct"]
        and grades["action"]["correct"]
    )


def summarize(runs: list[dict]) -> dict:
    """Return the success rate (from 0 to 1), the average cost and the average steps.

    Each run is {"grades": {...}, "cost_dollars": 0.004, "steps": 4}.
    """
    successes = 0
    cost = 0.0
    steps = 0
    for run in runs:
        if is_success(run["grades"]):
            successes += 1
        cost += run["cost_dollars"]
        steps += run["steps"]

    return {
        "success_rate": successes / len(runs),
        "average_cost": cost / len(runs),
        "average_steps": steps / len(runs),
    }


def load_runs(folder: Path, incident: str) -> list[dict]:
    """Join the grades of the judge with the cost and steps of each trace."""
    all_grades = json.loads((folder / f"grades_{JUDGE}.json").read_text())
    runs = []
    for file in sorted(folder.glob(f"{incident}-*.jsonl")):
        end = read_trace(file)[-1]
        runs.append(
            {
                "grades": all_grades[file.stem],
                "cost_dollars": end["cost_dollars"],
                "steps": end["steps"],
            }
        )
    return runs


def print_row(name: str, runs: list[dict]) -> None:
    result = summarize(runs)
    print(
        f"{name:<13}{result['success_rate']:>8.0%}"
        f"{result['average_cost']:>10.4f} ${result['average_steps']:>8.1f}"
    )


def main(folder: Path) -> None:
    print(f"{'':<13}{'success':>8}{'cost':>12}{'steps':>8}")
    all_runs = []
    for incident in INCIDENTS:
        runs = load_runs(folder, incident)
        if not runs:  # the first experiments only have three incidents
            continue
        print_row(incident, runs)
        all_runs += runs
    print_row("total", all_runs)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(EXPERIMENTS / sys.argv[1])
