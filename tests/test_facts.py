"""Test for the check of the runbook fact, with a fake judge."""

import asyncio

from evals.facts import has_fact


def test_the_judge_only_receives_the_fact_and_the_action():
    sent = []

    def fake_send(body):
        sent.append(body)
        return {"answers": {"fact": {"noul": 0.9}}}

    result = asyncio.run(has_fact("Take a snapshot", "Snapshot, then start", fake_send))
    assert result == {"probability": 0.9, "correct": True}
    assert sent[0]["state"] == {
        "fact": "Take a snapshot",
        "action": "Snapshot, then start",
    }
