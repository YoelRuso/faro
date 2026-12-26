"""Tests for the experiments and the grading by hand, with a fake model."""

import asyncio
import json

from evals import grade_by_hand
from evals.experiment import run_experiment
from harness.trace import read_trace
from tests.test_loop import FINAL_ANSWER, FakeModel


def test_runs_every_incident_five_times_and_only_repeats_the_unfinished(tmp_path):
    # One answer is missing, so one investigation crashes.
    asyncio.run(run_experiment(tmp_path, FakeModel(*[FINAL_ANSWER] * 14)))
    files = list(tmp_path.glob("*.jsonl"))
    last_events = [read_trace(file)[-1]["event"] for file in files]
    assert len(files) == 15
    assert last_events.count("crash") == 1

    second_model = FakeModel(FINAL_ANSWER)
    asyncio.run(run_experiment(tmp_path, second_model))
    assert len(second_model.requests) == 1
    assert all(read_trace(file)[-1]["event"] == "end" for file in files)


def test_grades_two_reports_per_incident_and_remembers_them(tmp_path, monkeypatch):
    asyncio.run(run_experiment(tmp_path, FakeModel(*[FINAL_ANSWER] * 15)))
    monkeypatch.setattr("builtins.input", lambda question: "y")
    grade_by_hand.main(tmp_path)
    grades = json.loads((tmp_path / "hand_grades.json").read_text())
    assert len(grades) == 6
    assert grades.popitem()[1] == {"culprit": True, "cause": True, "action": True}

    monkeypatch.setattr("builtins.input", lambda question: 1 / 0)  # must not ask again
    grade_by_hand.main(tmp_path)
