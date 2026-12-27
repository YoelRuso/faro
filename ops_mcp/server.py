"""The MCP server: publishes the tools the agent can use.

    python -m ops_mcp.server incident-01
    python -m ops_mcp.server incident-01 --no-runbooks   without search_runbooks

Whoever starts the server chooses the incident. The agent cannot change it.
"""

import sys
from datetime import datetime
from typing import Any

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

from ops_mcp import failures, runbook_search, search, summary
from ops_mcp.incident import Incident, Level, Service, in_interval, load_incident
from ops_mcp.runbooks import load_runbooks

READ_ONLY = ToolAnnotations(read_only_hint=True)

# The fields depend on the logs, so this description cannot be a docstring.
FAILURE_RATE_BY = """\
Count all the purchases and the failed ones for each value of a log field.

Use it to find out what the failed purchases have in common, or whether
they all fail the same. field must be one of: {fields}.
Failed means a 5xx error. It returns 20 values at most, highest failure
rate first.
Times are UTC in ISO format, like 2026-12-26T17:47:00.
"""


def build_server(incident: Incident, with_runbooks: bool = True) -> MCPServer:
    server = MCPServer("faro-ops")

    # The model never sees this code. It only gets the name of each function,
    # its docstring as the description, and its parameters with their types.
    # failure_rate_by is the exception: its description is built above.

    @server.tool(annotations=READ_ONLY)
    def list_deployments() -> list[dict]:
        """List every deployment, oldest first: time, service, version and message.

        Use it to find out what changed before a failure.
        """
        return sorted(incident.deployments, key=lambda event: event["time"])

    @server.tool(annotations=READ_ONLY)
    def get_metrics(
        service: Service,
        start: datetime | None = None,
        end: datetime | None = None,
    ) -> list[dict]:
        """Get the metrics of one service, one row every 10 seconds.

        Each row has the finished requests, how many failed with a 5xx error and
        p95_ms, the time in milliseconds that 95% of the requests did not exceed.
        inventory also has db_requests_waiting: requests waiting for a database
        connection. Times are UTC in ISO format, like 2026-12-26T17:47:00.
        """
        return [
            row
            for row in incident.metrics
            if row["service"] == service and in_interval(row, start, end)
        ]

    @server.tool(annotations=READ_ONLY)
    def summarize_logs(
        service: Service | None = None,
        start: datetime | None = None,
        end: datetime | None = None,
    ) -> dict[str, Any]:
        """Count the log messages, grouping the repeated ones, most common first.

        Each group has its count and the time of its first and last appearance.
        Use it before search_logs to get an overview without reading every line.
        Times are UTC in ISO format, like 2026-12-26T17:47:00.
        """
        return summary.summarize_logs(incident.logs, service, start, end)

    @server.tool(annotations=READ_ONLY)
    def search_logs(
        service: Service | None = None,
        level: Level | None = None,
        text: str | None = None,
        request_id: str | None = None,
        start: datetime | None = None,
        end: datetime | None = None,
    ) -> dict[str, Any]:
        """Search the log lines that match every filter, in the order they were written.

        It returns 20 lines at most and says how many matched. If there are
        more, narrow the search with another filter or a shorter interval.
        text is searched inside the message. Use request_id to follow one
        purchase through all the services.
        Times are UTC in ISO format, like 2026-12-26T17:47:00.
        """
        return search.search_logs(
            incident.logs, service, level, text, request_id, start, end
        )

    fields = ", ".join(failures.available_fields(incident.logs))

    @server.tool(
        annotations=READ_ONLY, description=FAILURE_RATE_BY.format(fields=fields)
    )
    def failure_rate_by(
        field: str,
        start: datetime | None = None,
        end: datetime | None = None,
    ) -> dict[str, Any]:
        try:
            return failures.failure_rate_by(incident.logs, field, start, end)
        except ValueError as error:
            # MCP hides the other exceptions. This one helps the agent to retry.
            raise ToolError(str(error)) from error

    if with_runbooks:
        runbooks = load_runbooks()

        @server.tool(annotations=READ_ONLY)
        def search_runbooks(query: str) -> dict[str, Any]:
            """Search the runbooks: what the company does in each problem.

            They say what to do, what not to do and who to contact. It returns 3
            whole documents at most, best match first. It compares words, so the
            exact text of an error is a good query. A result may be about
            another problem: compare its symptoms with what you have seen.
            """
            found = runbook_search.search_runbooks(runbooks, query)
            return {
                "summary": f"{len(found)} runbooks found",
                "runbooks": [{"name": r.name, "text": r.text} for r in found],
            }

    return server


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or sys.argv[2:] not in ([], ["--no-runbooks"]):
        sys.exit(__doc__)
    build_server(load_incident(sys.argv[1]), with_runbooks=len(sys.argv) == 2).run()
