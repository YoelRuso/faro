"""Searches the logs with filters and returns only a few lines."""

from datetime import datetime

from ops_mcp.incident import in_interval

MAX_RESULTS = 20


def search_logs(
    logs: list[dict],
    service: str | None = None,
    level: str | None = None,
    text: str | None = None,
    request_id: str | None = None,
    start: datetime | None = None,
    end: datetime | None = None,
) -> dict:
    """Return the first MAX_RESULTS log events that match every filter.

    A filter set to None is ignored. `text` is searched inside the message,
    ignoring upper and lower case.

    The result has this shape:
        {"summary": "Showing 20 of 2450", "events": [...]}
    """
    events = []
    for log in logs:
        if service is not None and log["service"] != service:
            continue
        if level is not None and log["level"] != level:
            continue
        if text is not None and text.lower() not in log["message"].lower():
            continue
        if request_id is not None and log["request_id"] != request_id:
            continue
        if not in_interval(log, start, end):
            continue

        events.append(log)

    # Cut at the end: stopping at 20 would hide how many matches there are.
    shown = events[:MAX_RESULTS]
    return {
        "summary": f"Showing {len(shown)} of {len(events)}",
        "events": shown,
    }
