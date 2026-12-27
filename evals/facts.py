"""Checks whether each action includes the fact that only the runbook says.

    python -m evals.facts with-search

Citing a runbook does not prove that the agent followed it. It uses Jev as the
judge, apart from the three usual grades so they stay comparable. It spends a
little credit and saves the result in the experiment folder.
"""

import asyncio
import json
import sys
from pathlib import Path

from evals.experiment import EXPERIMENTS, SIMULTANEOUS
from evals.grade_by_hand import ANSWERS
from evals.jev import JEV_MODEL, THRESHOLD, _question, _send
from harness.trace import read_trace

QUESTION = _question(
    "Does action tell the team what fact says?",
    "It gives the same instruction or warning, even as a secondary point.",
    "It does not mention it, or it says the opposite.",
)


async def has_fact(fact: str, action: str, send=_send) -> dict:
    body = {
        "model": JEV_MODEL,
        "state": {"fact": fact, "action": action},
        "questions": {"fact": QUESTION},
    }
    response = await asyncio.to_thread(send, body)
    probability = response["answers"]["fact"]["noul"]
    return {"probability": probability, "correct": probability >= THRESHOLD}


async def main(folder: Path) -> None:
    semaphore = asyncio.Semaphore(SIMULTANEOUS)

    async def check(file: Path, fact: str) -> dict:
        report = read_trace(file)[-1].get("report")
        if report is None:
            return {"correct": False}
        async with semaphore:
            return await has_fact(fact, report["recommended_action"])

    results = {}
    for answer_file in sorted(ANSWERS.glob("*.json")):
        fact = json.loads(answer_file.read_text()).get("runbook_fact")
        if fact is None:  # this incident has no runbook
            continue
        files = sorted(folder.glob(f"{answer_file.stem}-*.jsonl"))
        checks = await asyncio.gather(*(check(file, fact) for file in files))
        results |= {file.stem: c for file, c in zip(files, checks, strict=True)}
        right = sum(c["correct"] for c in checks)
        print(f"{answer_file.stem}  {right} of {len(files)}  {fact}")

    (folder / "facts_jev.json").write_text(json.dumps(results, indent=2) + "\n")
    print(f"\n{sum(r['correct'] for r in results.values())} of {len(results)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    asyncio.run(main(EXPERIMENTS / sys.argv[1]))
