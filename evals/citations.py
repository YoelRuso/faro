"""Checks which runbook each report cites, without a judge.

    python -m evals.citations with-search

expected_runbooks.json has the names accepted for each incident. "none" means
that there is no runbook for it and the agent has to say so.
"""

import json
import sys
from pathlib import Path

from evals.experiment import EXPERIMENTS, INCIDENTS
from harness.trace import read_trace

EXPECTED = Path(__file__).parent / "expected_runbooks.json"


def cited_runbook(file: Path) -> str:
    report = read_trace(file)[-1].get("report") or {}
    return report.get("runbook", "no report").strip().lower()


def main(folder: Path) -> None:
    expected = json.loads(EXPECTED.read_text())
    right = total = 0
    for incident in INCIDENTS:
        cited = [cited_runbook(file) for file in sorted(folder.glob(f"{incident}-*.jsonl"))]
        wrong = [name for name in cited if name not in expected[incident]]
        right += len(cited) - len(wrong)
        total += len(cited)
        print(f"{incident}  {len(cited) - len(wrong)} of {len(cited)}  wrong: {wrong}")
    print(f"\n{right} of {total} cite an accepted runbook")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(EXPERIMENTS / sys.argv[1])
