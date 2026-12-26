"""Tests for the traces, with a fake model and the real MCP server."""

import asyncio

import pytest

from harness.runner import run_incident
from harness.show_trace import main as show_trace
from harness.trace import Trace, read_trace
from tests.test_loop import FINAL_ANSWER, REPORT, FakeModel, answer, tool_use


@pytest.fixture
def trace_file(tmp_path):
    """The trace of an investigation with one tool that works and one that fails."""
    first = answer(
        tool_use("id_1", "list_deployments"),
        tool_use("id_2", "get_metrics", service="unknown"),
    )
    file = tmp_path / "traces" / "test.jsonl"
    model = FakeModel(first, FINAL_ANSWER)
    asyncio.run(run_incident("incident-01", model, Trace(file)))
    return file


def test_records_every_event_in_order(trace_file):
    events = [entry["event"] for entry in read_trace(trace_file)]
    assert events == [
        "start",
        "model_answer",
        "tool_result",
        "tool_result",
        "model_answer",
        "end",
    ]


def test_records_what_the_agent_saw_and_the_outcome(trace_file):
    trace = read_trace(trace_file)
    works, fails = trace[2], trace[3]
    assert "Tune database settings" in works["result"]
    assert not works["failed"]
    assert fails["failed"]
    assert trace[-1]["report"] == REPORT
    assert trace[-1]["steps"] == 2


def test_records_the_real_error_of_a_crash():
    trace = Trace()
    with pytest.raises(ExceptionGroup):  # the fake model has no answers
        asyncio.run(run_incident("incident-01", FakeModel(), trace))
    assert trace.events[-1]["event"] == "crash"
    assert "IndexError" in trace.events[-1]["error"]


def test_show_trace_prints_the_steps(trace_file, capsys):
    show_trace([str(trace_file)])
    printed = capsys.readouterr().out
    assert "Step 2" in printed
    assert "list_deployments {}" in printed
    assert "FAILED" in printed
