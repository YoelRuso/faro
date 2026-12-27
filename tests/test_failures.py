"""Tests for failure_rate_by, with a few invented purchases."""

from datetime import datetime

from ops_mcp.failures import available_fields, failure_rate_by


def purchase(request_id: str, second: int, quantity: int, status: int) -> list[dict]:
    """The first and last log lines of a purchase."""
    time = f"2026-12-26T17:00:{second:02}.000+00:00"
    common = {"time": time, "service": "checkout", "request_id": request_id}
    return [
        {**common, "message": "Purchase started", "quantity": quantity},
        {**common, "message": f"POST /purchases returned {status}"},
    ]


LOGS = [
    *purchase("a", 1, quantity=1, status=200),
    *purchase("b", 2, quantity=1, status=409),  # not a failure of the shop
    *purchase("c", 3, quantity=3, status=502),
    *purchase("d", 4, quantity=3, status=200),
    *purchase("e", 5, quantity=3, status=504),
    purchase("f", 6, quantity=1, status=502)[0],  # it has not finished
]


def test_counts_purchases_and_failures_with_the_worst_value_first():
    assert failure_rate_by(LOGS, "quantity") == {
        "summary": "Showing 2 of 2 values",
        "values": [
            {"value": 3, "purchases": 3, "failed": 2, "failure_rate": 0.67},
            {"value": 1, "purchases": 2, "failed": 0, "failure_rate": 0.0},
        ],
    }


def test_ignores_the_fields_that_only_failed_purchases_have():
    rejection = {**LOGS[4], "message": "Charge rejected", "amount_cents": -300}
    assert rejection["request_id"] == "c"  # a purchase that failed
    assert available_fields([*LOGS, rejection]) == ["quantity"]


def test_filters_by_time():
    start = datetime(2026, 12, 26, 17, 0, 4)
    [row] = failure_rate_by(LOGS, "quantity", start=start)["values"]
    assert (row["purchases"], row["failed"]) == (2, 1)
