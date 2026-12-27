"""Compares how often purchases fail depending on the value of a log field."""

from collections import defaultdict
from datetime import datetime

from ops_mcp.incident import in_interval

MAX_VALUES = 20
OUTCOME = "POST /purchases returned "  # checkout writes it when a purchase ends
# Every line has these, so they do not describe the purchase.
COMMON_FIELDS = {"time", "service", "level", "request_id", "message", "duration_ms"}


def available_fields(logs: list[dict]) -> list[str]:
    """Return the names of the fields that can be compared.

    A field that is only logged when a purchase fails would always show a 100%
    failure rate, so it must appear in some purchase that did not fail.
    """
    not_failed = {
        log["request_id"]
        for log in logs
        if log["message"].startswith(OUTCOME)
        and int(log["message"].removeprefix(OUTCOME)) < 500
    }
    names = {name for log in logs if log["request_id"] in not_failed for name in log}
    return sorted(names - COMMON_FIELDS)


def failure_rate_by(
    logs: list[dict],
    field: str,
    start: datetime | None = None,
    end: datetime | None = None,
) -> dict:
    """Return the finished purchases and the failed ones for each value of `field`.

    The value can come from any service: request_id joins the lines of a purchase.
    Failed means a 5xx answer, the same as in the metrics.

    The result has this shape:
        {"summary": "Showing 3 of 3 values",
         "values": [{"value": 1, "purchases": 50, "failed": 5, "failure_rate": 0.1}]}
    """
    available = available_fields(logs)
    if field not in available:
        raise ValueError(f"Unknown field {field!r}. Use one of {available}")

    value_of = {}  # request_id -> value of the field
    for log in logs:
        if field in log:
            value_of.setdefault(log["request_id"], log[field])

    purchases = defaultdict(int)
    failed = defaultdict(int)
    for log in logs:
        if not log["message"].startswith(OUTCOME) or not in_interval(log, start, end):
            continue
        if log["request_id"] not in value_of:
            continue
        value = value_of[log["request_id"]]
        status = int(log["message"].removeprefix(OUTCOME))
        purchases[value] += 1
        failed[value] += status >= 500

    rows = [
        {
            "value": value,
            "purchases": total,
            "failed": failed[value],
            "failure_rate": round(failed[value] / total, 2),
        }
        for value, total in purchases.items()
    ]
    rows.sort(key=lambda row: row["failure_rate"], reverse=True)
    shown = rows[:MAX_VALUES]
    return {
        "summary": f"Showing {len(shown)} of {len(rows)} values",
        "values": shown,
    }
