"""Runs the agent several times on every incident and saves the traces.

    python -m evals.experiment baseline

It spends credit. If it is interrupted, run it again: it only repeats the
investigations that did not finish.
"""

import asyncio
import sys
from pathlib import Path

from anthropic import AsyncAnthropic

from harness.runner import run_incident
from harness.trace import Trace, read_trace

EXPERIMENTS = Path(__file__).parent.parent / "experiments"
INCIDENTS = [f"incident-{number:02}" for number in range(1, 11)]
REPEATS = 5
SIMULTANEOUS = 5  # investigations at the same time


def is_finished(file: Path) -> bool:
    return file.exists() and read_trace(file)[-1]["event"] == "end"


async def run_experiment(
    folder: Path, client: AsyncAnthropic, incidents: list[str] = INCIDENTS
) -> None:
    # A semaphore lets only a few tasks through at the same time.
    semaphore = asyncio.Semaphore(SIMULTANEOUS)

    async def run_one(incident: str, number: int) -> None:
        file = folder / f"{incident}-{number}.jsonl"
        if is_finished(file):
            return
        async with semaphore:
            file.unlink(missing_ok=True)
            try:
                outcome = await run_incident(incident, client, Trace(file))
            except Exception as error:
                # One crash must not stop the others. The trace has the details.
                print(f"{file.stem}: CRASHED {error!r}", flush=True)
                return
        cost = f"{outcome.cost_dollars:.4f} dollars"
        print(f"{file.stem}: {outcome.status}, {outcome.steps} steps, {cost}")

    await asyncio.gather(
        *(
            run_one(incident, number)
            for incident in incidents
            for number in range(1, REPEATS + 1)
        )
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    asyncio.run(run_experiment(EXPERIMENTS / sys.argv[1], AsyncAnthropic()))
