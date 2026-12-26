"""Tests for the two judges. They use fake models, so they cost nothing."""

import asyncio
import json

import pytest

from evals import judge_config
from evals.grade import grade_experiment
from evals.jev import JEV_MODEL, grade_with_jev
from evals.judge import grade_with_claude
from tests.test_loop import FakeModel, answer, text

ANSWER = {
    "fault": "small-pool",
    "culprit": "inventory",
    "cause": "No database connections",
    "evidence": ["SECRET EVIDENCE"],
    "correct_action": "Roll back inventory",
    "wrong_actions": ["Change checkout"],
}
REPORT = {
    "culprit": "inventory 1.4",
    "cause": "The pool is exhausted",
    "evidence": ["SECRET EVIDENCE"],
    "recommended_action": "Go back to 1.3",
}
GRADES = {
    "culprit": {"reason": "Same service", "correct": True},
    "cause": {"reason": "Same failure", "correct": True},
    "action": {"reason": "It does not solve it", "correct": False},
}


def test_claude_returns_the_grades():
    model = FakeModel(answer(text(json.dumps(GRADES)), stop_reason="end_turn"))
    assert asyncio.run(grade_with_claude(model, ANSWER, REPORT)) == GRADES


def test_claude_receives_the_instructions_and_what_to_compare():
    model = FakeModel(answer(text(json.dumps(GRADES)), stop_reason="end_turn"))
    asyncio.run(grade_with_claude(model, ANSWER, REPORT))
    request = model.requests[0]
    assert request["model"] == judge_config.JUDGE_MODEL
    assert request["max_tokens"] == judge_config.JUDGE_MAX_TOKENS
    assert request["system"] == judge_config.JUDGE_PROMPT
    assert request["output_config"] == judge_config.JUDGE_OUTPUT_CONFIG
    [message] = request["messages"]
    assert message["role"] == "user"
    assert "No database connections" in message["content"]
    assert "The pool is exhausted" in message["content"]
    assert "SECRET EVIDENCE" not in message["content"]


def test_claude_fails_if_the_answer_is_cut_off():
    model = FakeModel(answer(text('{"culprit": {"rea'), stop_reason="max_tokens"))
    with pytest.raises(ValueError, match="max_tokens"):
        asyncio.run(grade_with_claude(model, ANSWER, REPORT))


def test_jev_turns_probabilities_into_grades():
    requests = []

    def fake_send(body):
        requests.append(body)
        chances = {"culprit": 0.98, "cause": 0.12, "action": 0.5}
        return {"answers": {part: {"noul": p} for part, p in chances.items()}}

    grades = asyncio.run(grade_with_jev(ANSWER, REPORT, fake_send))
    assert grades == {
        "culprit": {"probability": 0.98, "correct": True},
        "cause": {"probability": 0.12, "correct": False},
        "action": {"probability": 0.5, "correct": True},
    }
    assert requests[0]["model"] == JEV_MODEL
    assert "SECRET EVIDENCE" not in json.dumps(requests[0])


def test_grades_every_report_and_fails_the_unfinished(tmp_path):
    finished = {"event": "end", "report": REPORT}
    (tmp_path / "incident-01-1.jsonl").write_text(json.dumps(finished) + "\n")
    unfinished = {"event": "end", "report": None}
    (tmp_path / "incident-02-1.jsonl").write_text(json.dumps(unfinished) + "\n")
    received = []

    async def fake_grade(answer, report):
        received.append((answer["culprit"], report))
        return GRADES

    grades = asyncio.run(grade_experiment(tmp_path, fake_grade))
    assert received == [("inventory", REPORT)]
    assert grades["incident-01-1"] == GRADES
    assert not any(part["correct"] for part in grades["incident-02-1"].values())
