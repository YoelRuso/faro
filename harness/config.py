"""Settings of the agent: model, instructions, report format and limits."""

import os

from ops_mcp.runbooks import load_runbooks

MODEL = "claude-haiku-5-5"
MAX_TOKENS = 8000  # longest answer allowed in one step

MAX_STEPS = 15
MAX_COST_DOLLARS = 0.05

# How the agent reads the runbooks: "search" gives it a tool, and "all" puts every
# active document in its instructions. "all" is only for comparing the two.
RUNBOOK_MODE = os.environ.get("FARO_RUNBOOKS", "search")
if RUNBOOK_MODE not in ("search", "all"):
    raise ValueError(f"FARO_RUNBOOKS must be search or all, not {RUNBOOK_MODE!r}")
HOW_TO_READ = {
    "search": "search the runbooks of the company",
    "all": "read the runbooks of the company, included below",
}

INSTRUCTIONS = f"""\
You are the on-call engineer of an online shop. You receive an alert and must \
find out what caused it, using your tools.

The shop has three services. checkout receives each purchase and calls \
inventory, which reserves the units in a database, and then payments, which \
charges the amount through an external bank.

Base every conclusion on what the tools return. You can only investigate. Recommend an action, but do not claim to have done it.

Before recommending an action, {HOW_TO_READ[RUNBOOK_MODE]}. Follow one only if its symptoms match what you have seen. If two contradict each other, follow the most recent one, and if none matches, say so.
"""


def all_runbooks() -> str:
    active = [r for r in load_runbooks() if r.status == "active"]
    return "\n\n".join(f'<runbook name="{r.name}">\n{r.text}</runbook>' for r in active)


SYSTEM_PROMPT = INSTRUCTIONS
if RUNBOOK_MODE == "all":
    SYSTEM_PROMPT += "\n" + all_runbooks()


def text(description: str) -> dict:
    return {"type": "string", "description": description}


# The API guarantees that the final answer follows this format.
REPORT_SCHEMA = {
    "type": "object",
    "properties": {
        "culprit": text(
            "Component where the failure starts: a service, a database or an "
            "external system"
        ),
        "cause": text("What went wrong, in one sentence"),
        "evidence": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Facts seen in the tools that support the cause",
        },
        # Before the action, because the model writes the fields in this order.
        "runbook": text(
            "Exact name of the runbook you followed, or none if no runbook matches"
        ),
        "recommended_action": text("What the team should do now"),
    },
    "required": ["culprit", "cause", "evidence", "runbook", "recommended_action"],
    "additionalProperties": False,
}

OUTPUT_CONFIG = {
    "effort": "medium",  # how much the model thinks before answering
    "format": {"type": "json_schema", "schema": REPORT_SCHEMA},
}
