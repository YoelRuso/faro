"""Tests for the other tools, called through a real MCP client."""

import asyncio

import pytest
from mcp import Client

from ops_mcp.incident import load_incident
from ops_mcp.server import build_server


@pytest.fixture(scope="module")
def server():
    return build_server(load_incident("incident-01"))


def call(server, tool: str, **arguments):
    async def run():
        async with Client(server) as client:
            return await client.call_tool(tool, arguments)

    return asyncio.run(run())


def test_publishes_six_read_only_tools(server):
    async def run():
        async with Client(server) as client:
            return (await client.list_tools()).tools

    tools = asyncio.run(run())
    names = {tool.name for tool in tools}
    assert names == {
        "list_deployments",
        "get_metrics",
        "summarize_logs",
        "search_logs",
        "failure_rate_by",
        "search_runbooks",
    }
    assert all(tool.annotations.read_only_hint for tool in tools)


def test_list_deployments_ends_with_the_suspicious_one(server):
    deployments = call(server, "list_deployments").structured_content["result"]
    assert deployments[-1]["version"] == "1.4"


def test_get_metrics_filters_by_service_and_time(server):
    rows = call(
        server,
        "get_metrics",
        service="inventory",
        start="2026-12-26T17:48:00",
        end="2026-12-26T17:48:30",
    ).structured_content["result"]
    assert [row["db_requests_waiting"] for row in rows] == [97, 147, 198]


def test_summarize_logs_groups_repeated_messages(server):
    result = call(server, "summarize_logs", service="checkout").structured_content
    counts = {group["message"]: group["count"] for group in result["messages"]}
    assert counts["inventory did not respond within 5 s"] == 2450


def test_rejects_an_unknown_service(server):
    assert call(server, "get_metrics", service="answers").is_error


def test_failure_rate_by_lists_its_fields_in_the_description(server):
    async def run():
        async with Client(server) as client:
            return (await client.list_tools()).tools

    [tool] = [t for t in asyncio.run(run()) if t.name == "failure_rate_by"]
    assert "one of: product_id, quantity." in tool.description


def test_failure_rate_by_explains_an_unknown_field(server):
    result = call(server, "failure_rate_by", field="color")
    assert result.is_error
    assert "quantity" in result.content[0].text


def test_search_runbooks_returns_whole_documents_with_their_name(server):
    result = call(server, "search_runbooks", query="lock timeout").structured_content
    names = [runbook["name"] for runbook in result["runbooks"]]
    assert "stock-count-stuck" in names
    assert all("status: active" in runbook["text"] for runbook in result["runbooks"])


def test_can_be_built_without_the_runbooks():
    async def run():
        server = build_server(load_incident("incident-01"), with_runbooks=False)
        async with Client(server) as client:
            return (await client.list_tools()).tools

    assert "search_runbooks" not in {tool.name for tool in asyncio.run(run())}
