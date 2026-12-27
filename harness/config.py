"""Settings of the agent: model, instructions, report format and limits."""

MODEL = "claude-haiku-5-5"
MAX_TOKENS = 8000  # longest answer allowed in one step

MAX_STEPS = 15
MAX_COST_DOLLARS = 0.05

SYSTEM_PROMPT = """\
You are the on-call engineer of an online shop. You receive an alert and must \
find out what caused it, using your tools.

The shop has three services. checkout receives each purchase and calls \
inventory, which reserves the units in a database, and then payments, which \
charges the amount through an external bank.

Base every conclusion on what the tools return. You can only investigate. Recommend an action, but do not claim to have done it.
"""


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
        "cause": text(
            "What went wrong and which purchases it affects, in one sentence"
        ),
        "evidence": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Facts seen in the tools that support the cause",
        },
        "recommended_action": text("What the team should do now"),
    },
    "required": ["culprit", "cause", "evidence", "recommended_action"],
    "additionalProperties": False,
}

OUTPUT_CONFIG = {
    "effort": "medium",  # how much the model thinks before answering
    "format": {"type": "json_schema", "schema": REPORT_SCHEMA},
}
