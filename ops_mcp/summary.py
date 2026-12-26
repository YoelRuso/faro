"""Groups repeated log messages, so thousands of lines fit in a few."""

from datetime import datetime

from ops_mcp.incident import in_interval

MAX_GROUPS = 20


def summarize_logs(
    logs: list[dict],
    service: str | None = None,
    start: datetime | None = None,
    end: datetime | None = None,
) -> dict:
    groups: dict[tuple, dict] = {}
    for event in logs:
        if service and event["service"] != service:
            continue
        if not in_interval(event, start, end):
            continue

        key = (event["service"], event["level"], event["message"])
        if key not in groups:
            groups[key] = {
                "count": 0,
                "service": event["service"],
                "level": event["level"],
                "message": event["message"],
                "first": event["time"],
            }
        groups[key]["count"] += 1
        groups[key]["last"] = event["time"]

    most_common = sorted(groups.values(), key=lambda g: g["count"], reverse=True)
    shown = most_common[:MAX_GROUPS]
    return {
        "summary": f"Showing {len(shown)} of {len(groups)} different messages",
        "messages": shown,
    }
