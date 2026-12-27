"""Tests for the experiments and the grading by hand, with a fake model."""

import asyncio
import json

from evals import grade_by_hand
from evals.experiment import INCIDENTS, REPEATS, run_experiment
from harness.trace import read_trace
from tests.test_loop import FINAL_ANSWER, FakeModel

TOTAL = len(INCIDENTS) * REPEATS


def test_runs_every_incident_five_times_and_only_repeats_the_unfinished(tmp_path):
    # One answer is missing, so one investigation crashes.
    asyncio.run(run_experiment(tmp_path, FakeModel(*[FINAL_ANSWER] * (TOTAL - 1))))
    files = list(tmp_path.glob("*.jsonl"))
    last_events = [read_trace(file)[-1]["event"] for file in files]
    assert len(files) == TOTAL
    assert last_events.count("crash") == 1

    second_model = FakeModel(FINAL_ANSWER)
    asyncio.run(run_experiment(tmp_path, second_model))
    assert len(second_model.requests) == 1
    assert all(read_trace(file)[-1]["event"] == "end" for file in files)


def test_grades_two_reports_per_incident_and_remembers_them(tmp_path, monkeypatch):
    # Invented answers, so the test does not depend on the real ones.
    answers = tmp_path / "answers"
    answers.mkdir()
    for incident in INCIDENTS:
        (answers / f"{incident}.json").write_text('{"culprit": "inventory"}')
    monkeypatch.setattr(grade_by_hand, "ANSWERS", answers)

    asyncio.run(run_experiment(tmp_path, FakeModel(*[FINAL_ANSWER] * TOTAL)))
    monkeypatch.setattr("builtins.input", lambda question: "y")
    grade_by_hand.main(tmp_path, [])
    grades = json.loads((tmp_path / "hand_grades.json").read_text())
    assert len(grades) == 2 * len(INCIDENTS)
    assert grades.popitem()[1] == {"culprit": True, "cause": True, "action": True}

    monkeypatch.setattr("builtins.input", lambda question: 1 / 0)  # must not ask again
    grade_by_hand.main(tmp_path, [])


def test_grades_only_the_reports_it_is_asked_for(tmp_path, monkeypatch):
    end = {"event": "end", "report": {"culprit": "inventory"}}
    (tmp_path / "incident-01-3.jsonl").write_text(json.dumps(end) + "\n")
    monkeypatch.setattr("builtins.input", lambda question: "n")
    grade_by_hand.main(tmp_path, ["incident-01-3"])
    grades = json.loads((tmp_path / "hand_grades.json").read_text())
    assert list(grades) == ["incident-01-3"]
