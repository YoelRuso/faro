"""The outcome of an investigation."""

import json
from dataclasses import dataclass
from typing import Literal

from anthropic.types import Message


@dataclass
class Investigation:
    status: Literal["completed", "incomplete"]
    report: dict | None = None  # only when it is completed
    reason: str = ""  # why it stopped, only when it is incomplete
    steps: int = 0
    cost_dollars: float = 0.0


def read_report(response: Message) -> dict:
    """Read the final report, which comes as JSON in the last text block."""
    texts = [block.text for block in response.content if block.type == "text"]
    return json.loads(texts[-1])
