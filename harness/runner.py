"""Runs one investigation of a recorded incident and saves its trace."""

import sys
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from anthropic import AsyncAnthropic
from mcp import Client, StdioServerParameters

from harness.config import INSTRUCTIONS, MODEL, OUTPUT_CONFIG, RUNBOOK_MODE
from harness.investigation import Investigation
from harness.loop import investigate
from harness.toolbox import Toolbox
from harness.trace import Trace
from ops_mcp.incident import RECORDINGS

TRACES = Path(__file__).parent.parent / "traces"


def new_trace_file(incident: str) -> Path:
    now = datetime.now().strftime("%Y%m%d-%H%M%S")
    # The random ending avoids clashes between simultaneous investigations.
    return TRACES / f"{now}-{incident}-{uuid4().hex[:4]}.jsonl"


async def run_incident(
    incident: str, client: AsyncAnthropic, trace: Trace
) -> Investigation:
    alert = (RECORDINGS / incident / "alert.json").read_text()
    trace.record(
        "start",
        incident=incident,
        alert=alert,
        model=MODEL,
        effort=OUTPUT_CONFIG["effort"],
        runbook_mode=RUNBOOK_MODE,
        system_prompt=INSTRUCTIONS,  # without the runbooks, which are in the repository
    )

    # The MCP server runs as a separate process and dies when we finish.
    arguments = ["-m", "ops_mcp.server", incident]
    if RUNBOOK_MODE == "all":
        arguments.append("--no-runbooks")  # the agent already has them
    mcp_server = StdioServerParameters(command=sys.executable, args=arguments)
    async with Client(mcp_server) as mcp_client:
        toolbox = Toolbox(mcp_client)
        try:
            outcome = await investigate(client, toolbox, f"Alert:\n{alert}", trace)
        except Exception as error:
            # Record it here: outside, the MCP client hides it in a group.
            trace.record("crash", error=repr(error))
            raise

    trace.record("end", **asdict(outcome))
    return outcome
