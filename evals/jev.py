"""The judge that uses Jev, a decision model: it returns probabilities, not text."""

import asyncio
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

from evals.judge import what_to_compare

JEV_URL = "https://openrouter.ai/api/v1/decisions"
JEV_MODEL = "typesafe/jev-1.16"  # a fixed version, so the results can be compared
THRESHOLD = 0.5  # from this probability on, the part counts as right
TIMEOUT_SECONDS = 30
ENV_FILE = Path(__file__).parent.parent / ".env"


def _question(instructions: str, yes: str, no: str) -> dict:
    return {
        "type": "noul",  # a yes or no question
        "instructions": f"{instructions} Compare the meaning, not the words.",
        "criteria": {"true": yes, "false": no},
    }


# The same rules as JUDGE_PROMPT, written as separate questions.
QUESTIONS = {
    "culprit": _question(
        "Is the culprit in report right, according to correct_answer?",
        "It points to the same service or external system, or to a change made in it.",
        "It blames another one or does not choose.",
    ),
    "cause": _question(
        "Is the cause in report right and complete, according to correct_answer?",
        "It describes the same failure and includes everything that the cause in"
        " correct_answer specifies. Extra correct details are fine.",
        "It describes a different kind of failure in the same system, or it leaves"
        " out something that the cause in correct_answer specifies, such as which"
        " items are affected.",
    ),
    "action": _question(
        "Would the action in report solve the problem, according to correct_answer?",
        "Following it would solve the whole problem, even if the cause in report is"
        " incomplete. Secondary suggestions, and warnings against a wrong action,"
        " do not count.",
        "It would not solve the whole problem, or its main proposal is one of the"
        " wrong_actions.",
    ),
}


def _api_key() -> str:
    name = "OPENROUTER_API_KEY"
    key = os.environ.get(name, "")
    if not key and ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            if line.startswith(f"{name}="):
                key = line.split("=", 1)[1].strip().strip("\"'")
    if not key:
        raise SystemExit(f"{name} is missing. Copy .env.example to .env and fill it in")
    return key


def _send(body: dict) -> dict:
    request = Request(
        JEV_URL,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {_api_key()}",
            "Content-Type": "application/json",
        },
    )
    with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return json.load(response)


async def grade_with_jev(answer: dict, report: dict, send=_send) -> dict:
    """Return {"culprit": {"probability": ..., "correct": ...}, ...}."""
    body = {
        "model": JEV_MODEL,
        "state": what_to_compare(answer, report),
        "questions": QUESTIONS,
    }
    # urlopen blocks, so it runs in another thread and lets the others continue.
    response = await asyncio.to_thread(send, body)
    grades = {}
    for part in QUESTIONS:
        probability = response["answers"][part]["noul"]
        grades[part] = {
            "probability": probability,
            "correct": probability >= THRESHOLD,
        }
    return grades
