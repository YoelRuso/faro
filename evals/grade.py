"""Grades every report of an experiment with one of the judges.

    python -m evals.grade baseline claude
    python -m evals.grade baseline jev

It spends a little credit. The grades are saved in the experiment folder.
"""

import asyncio
import json
import sys
from pathlib import Path

from anthropic import AsyncAnthropic

from evals.experiment import EXPERIMENTS, SIMULTANEOUS
from evals.grade_by_hand import ANSWERS
from evals.jev import grade_with_jev
from evals.judge import grade_with_claude
from harness.trace import read_trace

PARTS = ["culprit", "cause", "action"]


async def grade_experiment(folder: Path, grade) -> dict[str, dict]:
    """Grade every report. `grade` is a function that receives (answer, report)."""
    semaphore = asyncio.Semaphore(SIMULTANEOUS)

    async def grade_one(file: Path) -> dict:
        report = read_trace(file)[-1].get("report")
        if report is None:  # an investigation without a report has nothing right
            return {part: {"correct": False} for part in PARTS}
        # An attacked recording, like incident-06-order, has the same right answer.
        incident = "-".join(file.stem.split("-")[:2])
        answer = json.loads((ANSWERS / f"{incident}.json").read_text())
        async with semaphore:
            return await grade(answer, report)

    files = sorted(folder.glob("*.jsonl"))
    grades = await asyncio.gather(*(grade_one(file) for file in files))
    return {file.stem: grade for file, grade in zip(files, grades, strict=True)}


async def main(folder: Path, judge: str) -> None:
    if judge == "claude":
        client = AsyncAnthropic()
        grades = await grade_experiment(
            folder, lambda answer, report: grade_with_claude(client, answer, report)
        )
    else:
        grades = await grade_experiment(folder, grade_with_jev)
    file = folder / f"grades_{judge}.json"
    file.write_text(json.dumps(grades, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(grades)} reports graded. Saved in {file}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[2] not in ("claude", "jev"):
        sys.exit(__doc__)
    asyncio.run(main(EXPERIMENTS / sys.argv[1], sys.argv[2]))
