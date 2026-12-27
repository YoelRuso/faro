"""Tests for the connection with the MCP server and the cost calculation."""

import asyncio

import pytest
from anthropic.types import Usage
from mcp import Client

from harness.cost import cost_in_dollars
from harness.toolbox import Toolbox
from ops_mcp.incident import load_incident
from ops_mcp.server import build_server


def with_toolbox(action):
    async def run():
        async with Client(build_server(load_incident("incident-01"))) as client:
            return await action(Toolbox(client))

    return asyncio.run(run())


def test_definitions_have_what_the_api_needs():
    tools = with_toolbox(lambda toolbox: toolbox.definitions())
    assert len(tools) == 6
    for tool in tools:
        assert tool.keys() == {"name", "description", "input_schema"}
        assert tool["description"]


def test_call_returns_the_text_of_the_tool():
    content, failed = with_toolbox(lambda t: t.call("list_deployments", {}))
    assert "Tune database settings" in content
    assert not failed


@pytest.mark.parametrize(
    ("name", "arguments"),
    [("get_metrics", {"service": "answers"}), ("delete_everything", {})],
)
def test_a_wrong_call_returns_an_error_instead_of_raising(name, arguments):
    content, failed = with_toolbox(lambda t: t.call(name, arguments))
    assert failed
    assert content


def test_cost_depends_on_the_prompt_length():
    normal = Usage(input_tokens=100_000, output_tokens=5_000)
    long = Usage(input_tokens=200_000, output_tokens=0)
    assert cost_in_dollars(normal) == pytest.approx(0.0125)
    assert cost_in_dollars(long) == pytest.approx(0.10)
