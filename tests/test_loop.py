"""Tests for the agent loop. They use a fake model, so they cost nothing."""

import asyncio
import json

import pytest
from anthropic.types import Message, TextBlock, ToolUseBlock, Usage

from harness import config
from harness.loop import ask_model, investigate, run_tools
from harness.trace import Trace


class FakeModel:
    """Pretends to be the Anthropic client: `client.messages.create(...)`.

    It returns the prepared answers in order and remembers what it received.
    """

    def __init__(self, *answers):
        self.answers = list(answers)
        self.requests = []
        self.messages = self

    async def create(self, **request):
        # Copy the messages: the loop keeps adding to the same list.
        self.requests.append({**request, "messages": list(request["messages"])})
        return self.answers.pop(0)


TOOLS = [{"name": "list_deployments"}]
MESSAGES = [{"role": "user", "content": "checkout is failing"}]


def test_ask_model_returns_the_answer():
    model = FakeModel("the answer")
    assert asyncio.run(ask_model(model, TOOLS, MESSAGES)) == "the answer"


def test_ask_model_sends_everything_the_model_needs():
    model = FakeModel("the answer")
    asyncio.run(ask_model(model, TOOLS, MESSAGES))
    assert model.requests == [
        {
            "model": config.MODEL,
            "max_tokens": config.MAX_TOKENS,
            "system": config.SYSTEM_PROMPT,
            "output_config": config.OUTPUT_CONFIG,
            "tools": TOOLS,
            "messages": MESSAGES,
        }
    ]


class FakeToolbox:
    """Pretends to be the Toolbox and remembers the tools it was asked to run."""

    def __init__(self):
        self.calls = []

    async def definitions(self):
        return TOOLS

    async def call(self, name, arguments):
        self.calls.append((name, arguments))
        if name == "broken_tool":
            return "The tool failed", True
        return f"result of {name}", False


def text(content: str) -> TextBlock:
    return TextBlock(type="text", text=content)


def tool_use(id: str, name: str, **arguments) -> ToolUseBlock:
    return ToolUseBlock(type="tool_use", id=id, name=name, input=arguments)


def answer(*blocks, stop_reason="tool_use", tokens=(1000, 100)) -> Message:
    return Message(
        id="msg_1",
        type="message",
        role="assistant",
        model=config.MODEL,
        content=list(blocks),
        stop_reason=stop_reason,
        usage=Usage(input_tokens=tokens[0], output_tokens=tokens[1]),
    )


def test_run_tools_runs_the_tool_and_returns_its_result():
    toolbox = FakeToolbox()
    response = answer(tool_use("id_1", "get_metrics", service="inventory"))
    results = asyncio.run(run_tools(toolbox, response, Trace()))
    assert toolbox.calls == [("get_metrics", {"service": "inventory"})]
    assert results == [
        {
            "type": "tool_result",
            "tool_use_id": "id_1",
            "content": "result of get_metrics",
            "is_error": False,
        }
    ]


def test_run_tools_ignores_the_text():
    response = answer(text("Let me check"), tool_use("id_1", "list_deployments"))
    results = asyncio.run(run_tools(FakeToolbox(), response, Trace()))
    assert len(results) == 1


def test_run_tools_answers_every_tool_with_its_own_id():
    response = answer(tool_use("id_1", "get_metrics"), tool_use("id_2", "search_logs"))
    results = asyncio.run(run_tools(FakeToolbox(), response, Trace()))
    assert [result["tool_use_id"] for result in results] == ["id_1", "id_2"]


def test_run_tools_tells_the_model_when_a_tool_fails():
    response = answer(tool_use("id_1", "broken_tool"))
    results = asyncio.run(run_tools(FakeToolbox(), response, Trace()))
    assert results[0]["is_error"] is True
    assert results[0]["content"] == "The tool failed"


REPORT = {
    "culprit": "inventory",
    "cause": "No free connections",
    "evidence": ["The queue grows"],
    "recommended_action": "Roll back",
}
FINAL_ANSWER = answer(text(json.dumps(REPORT)), stop_reason="end_turn")


def test_investigate_returns_the_report():
    model = FakeModel(FINAL_ANSWER)
    outcome = asyncio.run(investigate(model, FakeToolbox(), "checkout is failing", Trace()))
    assert outcome.status == "completed"
    assert outcome.report == REPORT


def test_investigate_starts_with_the_alert_and_the_tools():
    model = FakeModel(FINAL_ANSWER)
    asyncio.run(investigate(model, FakeToolbox(), "checkout is failing", Trace()))
    first_request = model.requests[0]
    assert first_request["tools"] == TOOLS
    assert first_request["messages"] == [
        {"role": "user", "content": "checkout is failing"}
    ]


def test_investigate_repeats_and_sends_the_whole_history():
    first = answer(tool_use("id_1", "get_metrics"))
    second = answer(tool_use("id_2", "search_logs"))
    model = FakeModel(first, second, FINAL_ANSWER)
    toolbox = FakeToolbox()

    outcome = asyncio.run(investigate(model, toolbox, "checkout is failing", Trace()))

    assert outcome.report == REPORT
    assert [name for name, _ in toolbox.calls] == ["get_metrics", "search_logs"]
    history = model.requests[-1]["messages"]
    assert [message["role"] for message in history] == [
        "user",  # the alert
        "assistant",  # asks for get_metrics
        "user",  # its result
        "assistant",  # asks for search_logs
        "user",  # its result
    ]
    assert history[1]["content"] == first.content
    assert history[2]["content"][0]["tool_use_id"] == "id_1"


def test_investigate_counts_steps_and_cost():
    # Each fake answer costs 0.00015 dollars.
    model = FakeModel(answer(tool_use("id_1", "get_metrics")), FINAL_ANSWER)
    outcome = asyncio.run(investigate(model, FakeToolbox(), "checkout is failing", Trace()))
    assert outcome.steps == 2
    assert outcome.cost_dollars == pytest.approx(0.0003)


def test_investigate_stops_at_the_step_limit():
    model = FakeModel(*[answer(tool_use("id_1", "get_metrics"))] * 100)
    outcome = asyncio.run(investigate(model, FakeToolbox(), "checkout is failing", Trace()))
    assert outcome.status == "incomplete"
    assert outcome.report is None
    assert outcome.steps == config.MAX_STEPS
    assert "step" in outcome.reason


def test_investigate_stops_at_the_cost_limit():
    # Each of these answers costs 0.013 dollars, so the fourth one is too much.
    expensive = answer(tool_use("id_1", "get_metrics"), tokens=(80_000, 10_000))
    toolbox = FakeToolbox()
    outcome = asyncio.run(
        investigate(FakeModel(*[expensive] * 100), toolbox, "checkout is failing", Trace())
    )
    assert outcome.status == "incomplete"
    assert outcome.steps == 4
    assert outcome.cost_dollars == pytest.approx(0.052)
    assert "cost" in outcome.reason


def test_investigate_is_incomplete_if_the_answer_is_cut_off():
    cut_off = answer(text('{"culprit": "inv'), stop_reason="max_tokens")
    outcome = asyncio.run(
        investigate(FakeModel(cut_off), FakeToolbox(), "checkout is failing", Trace())
    )
    assert outcome.status == "incomplete"
    assert "max_tokens" in outcome.reason
