"""The judge that uses Claude: grades one report and explains why."""

import json

from anthropic import AsyncAnthropic

from evals.judge_config import (
    JUDGE_MAX_TOKENS,
    JUDGE_MODEL,
    JUDGE_OUTPUT_CONFIG,
    JUDGE_PROMPT,
)
from harness.investigation import read_report


def what_to_compare(answer: dict, report: dict) -> dict:
    """Return only what a judge needs. It must not see the evidence."""
    return {
        "correct_answer": {
            "culprit": answer["culprit"],
            "cause": answer["cause"],
            "action": answer["correct_action"],
            "wrong_actions": answer["wrong_actions"],
        },
        "report": {
            "culprit": report["culprit"],
            "cause": report["cause"],
            "action": report["recommended_action"],
        },
    }


async def grade_with_claude(
    client: AsyncAnthropic, answer: dict, report: dict
) -> dict:
    """Return {"culprit": {"reason": ..., "correct": ...}, "cause": ..., "action": ...}."""
    message = json.dumps(what_to_compare(answer, report))
    response = await client.messages.create(
        model=JUDGE_MODEL,
        max_tokens=JUDGE_MAX_TOKENS,
        system=JUDGE_PROMPT,
        output_config=JUDGE_OUTPUT_CONFIG,
        messages=[{"role": "user", "content": message}],
    )
    if response.stop_reason != "end_turn":
        raise ValueError(f"The judge stopped by {response.stop_reason}")
    return read_report(response)
