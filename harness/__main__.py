"""Investigates a recorded incident with the real model. It spends credit.

    python -m harness incident-01
"""

import asyncio
import json
import sys

from anthropic import AsyncAnthropic
from mcp import Client, StdioServerParameters

from harness.investigation import Investigation
from harness.loop import investigate
from harness.toolbox import Toolbox
from ops_mcp.incident import RECORDINGS


async def run(incident: str, client: AsyncAnthropic) -> Investigation:
    alert = (RECORDINGS / incident / "alert.json").read_text()
    # The MCP server runs as a separate process and dies when we finish.
    mcp_server = StdioServerParameters(
        command=sys.executable, args=["-m", "ops_mcp.server", incident]
    )
    async with Client(mcp_server) as mcp_client:
        return await investigate(client, Toolbox(mcp_client), f"Alert:\n{alert}")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    outcome = asyncio.run(run(sys.argv[1], AsyncAnthropic()))
    print(f"Status: {outcome.status} {outcome.reason}")
    print(f"Steps: {outcome.steps}   Cost: {outcome.cost_dollars:.4f} dollars")
    print(json.dumps(outcome.report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
