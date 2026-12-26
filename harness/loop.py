"""The agent loop."""

import time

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
from harness.trace import Trace


def milliseconds_since(start: float) -> int:
    return round((time.perf_counter() - start) * 1000)


def readable_content(response: Message) -> list[dict]:
    """Return the blocks of an answer without the parts only the API reads."""
    return [
        block.model_dump(exclude_none=True, exclude={"signature"})
        for block in response.content
    ]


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


async def run_tools(
    toolbox: Toolbox, response: Message, trace: Trace
) -> list[dict]:
    """Run every tool the model asked for and return one result for each."""
    results = []
    for block in response.content:
        if block.type != "tool_use":
            continue
        start = time.perf_counter()
        content, failed = await toolbox.call(block.name, block.input)
        trace.record(
            "tool_result",
            id=block.id,
            name=block.name,
            arguments=block.input,
            result=content,
            failed=failed,
            duration_ms=milliseconds_since(start),
        )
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
    client: AsyncAnthropic, toolbox: Toolbox, alert: str, trace: Trace
) -> Investigation:
    """Let the model use tools until it delivers its report."""
    tools = await toolbox.definitions()
    messages = [{"role": "user", "content": alert}]

    cost = 0.0
    for step in range(1, MAX_STEPS + 1):
        start = time.perf_counter()
        response = await ask_model(client, tools, messages)
        step_cost = cost_in_dollars(response.usage)
        cost += step_cost
        trace.record(
            "model_answer",
            step=step,
            stop_reason=response.stop_reason,
            content=readable_content(response),
            input_tokens=response.usage.input_tokens,
            output_tokens=response.usage.output_tokens,
            cost_dollars=step_cost,
            duration_ms=milliseconds_since(start),
        )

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
        results = await run_tools(toolbox, response, trace)
        messages.append({"role": "user", "content": results})

    return Investigation(
        status="incomplete",
        reason="step limit reached",
        steps=MAX_STEPS,
        cost_dollars=cost,
    )
