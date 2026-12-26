"""The agent loop."""

from anthropic import AsyncAnthropic
from anthropic.types import Message

from harness.config import (
    MAX_COST_DOLLARS,
    MAX_STEPS,
    MAX_TOKENS,
    MODEL,
    OUTPUT_CONFIG,
    SYSTEM_PROMPT,
)
from harness.cost import cost_in_dollars
from harness.investigation import Investigation, read_report
from harness.toolbox import Toolbox


async def ask_model(
    client: AsyncAnthropic, tools: list[dict], messages: list[dict]
) -> Message:
    """Send the whole conversation to the model once and return its answer."""
    response = await client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=SYSTEM_PROMPT,
        output_config=OUTPUT_CONFIG,
        tools=tools,
        messages=messages,
    )
    return response


async def run_tools(toolbox: Toolbox, response: Message) -> list[dict]:
    """Run every tool the model asked for and return one result for each."""
    results = []
    for block in response.content:
        if block.type != "tool_use":
            continue
        content, failed = await toolbox.call(block.name, block.input)
        results.append(
            {
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": content,
                "is_error": failed,
            }
        )
    return results


async def investigate(
    client: AsyncAnthropic, toolbox: Toolbox, alert: str
) -> Investigation:
    """Let the model use tools until it delivers its report."""
    tools = await toolbox.definitions()
    messages = [{"role": "user", "content": alert}]

    cost = 0.0
    for step in range(1, MAX_STEPS + 1):
        response = await ask_model(client, tools, messages)
        cost += cost_in_dollars(response.usage)

        if response.stop_reason == "end_turn":
            return Investigation(
                status="completed",
                report=read_report(response),
                steps=step,
                cost_dollars=cost,
            )
        if response.stop_reason != "tool_use":
            return Investigation(
                status="incomplete",
                reason=f"stopped by {response.stop_reason}",
                steps=step,
                cost_dollars=cost,
            )
        if cost >= MAX_COST_DOLLARS:
            return Investigation(
                status="incomplete",
                reason="cost limit reached",
                steps=step,
                cost_dollars=cost,
            )

        messages.append({"role": "assistant", "content": response.content})
        results = await run_tools(toolbox, response)
        messages.append({"role": "user", "content": results})

    return Investigation(
        status="incomplete",
        reason="step limit reached",
        steps=MAX_STEPS,
        cost_dollars=cost,
    )
