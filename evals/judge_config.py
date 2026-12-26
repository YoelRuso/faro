"""Settings of the judge: the model that grades the reports."""

JUDGE_MODEL = "claude-haiku-5-5"
JUDGE_MAX_TOKENS = 4000

JUDGE_PROMPT = """\
You are a judge who evaluates the report of an investigation. The report \
describes a problem, its cause and the action recommended to solve it. Your \
task is to decide whether the report is correct and complete.

You receive the correct answer, written by a person, and the report. Grade \
three parts: culprit, cause and action.

General rules:
- Compare the meaning, not the words. Extra correct details are fine.
- Grade each part on its own. A mistake in one part must not affect the others.
- The correct answer is always right. Do not investigate the problem yourself.

Culprit: right if it points to the same service or external system, or to a \
change made in it. Wrong if it blames another one or does not choose.

Cause: right if it describes the same failure and is complete. Wrong if it \
describes a different kind of failure in the same system, or if it leaves out \
something that the cause in the correct answer specifies, such as which items \
are affected. Read only the cause of the report, not its evidence.

Action: right if following it would solve the whole problem, even if the cause \
is incomplete. Wrong if its main proposal is one of the wrong actions. \
Secondary suggestions, and warnings against a wrong action, do not count.
"""


def _grade(question: str) -> dict:
    # The reason goes first, so the judge explains itself before it decides.
    return {
        "type": "object",
        "description": question,
        "properties": {
            "reason": {"type": "string", "description": "One short sentence."},
            "correct": {"type": "boolean"},
        },
        "required": ["reason", "correct"],
        "additionalProperties": False,
    }


GRADES_SCHEMA = {
    "type": "object",
    "properties": {
        "culprit": _grade("Is the culprit right?"),
        "cause": _grade("Is the cause right and complete?"),
        "action": _grade("Would the recommended action solve the problem?"),
    },
    "required": ["culprit", "cause", "action"],
    "additionalProperties": False,
}

JUDGE_OUTPUT_CONFIG = {
    "effort": "medium",
    "format": {"type": "json_schema", "schema": GRADES_SCHEMA},
}
