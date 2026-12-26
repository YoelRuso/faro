"""Tests for search_logs. Run them with: pytest tests/test_search_logs.py"""

from datetime import datetime

from ops_mcp.search import search_logs


def event(time: str, service: str, level: str, message: str, request_id: str) -> dict:
    return {
        "time": f"2026-12-26T{time}.000+00:00",
        "service": service,
        "level": level,
        "message": message,
        "request_id": request_id,
    }


LOGS = [
    event("17:00:00", "checkout", "INFO", "Purchase started", "aaa"),
    event("17:00:01", "inventory", "WARNING", "Not enough units", "aaa"),
    event("17:00:02", "checkout", "INFO", "Purchase started", "bbb"),
    event("17:00:03", "payments", "ERROR", "Bank request failed", "bbb"),
    event("17:00:04", "checkout", "ERROR", "payments returned 502", "bbb"),
]


def test_without_filters_returns_everything():
    assert search_logs(LOGS)["events"] == LOGS


def test_filters_by_service():
    assert search_logs(LOGS, service="payments")["events"] == [LOGS[3]]


def test_filters_by_level():
    assert search_logs(LOGS, level="ERROR")["events"] == [LOGS[3], LOGS[4]]


def test_filters_by_request_id():
    assert search_logs(LOGS, request_id="aaa")["events"] == [LOGS[0], LOGS[1]]


def test_text_ignores_upper_and_lower_case():
    assert search_logs(LOGS, text="BANK")["events"] == [LOGS[3]]


def test_filters_by_time():
    found = search_logs(
        LOGS,
        start=datetime(2026, 12, 26, 17, 0, 1),
        end=datetime(2026, 12, 26, 17, 0, 3),
    )
    assert found["events"] == [LOGS[1], LOGS[2], LOGS[3]]


def test_an_event_must_match_every_filter():
    found = search_logs(LOGS, service="checkout", level="ERROR")
    assert found["events"] == [LOGS[4]]


def test_returns_20_events_at_most_and_says_how_many_there_are():
    found = search_logs(LOGS * 10)
    assert len(found["events"]) == 20
    assert found["summary"] == "Showing 20 of 50"


def test_the_total_only_counts_the_matches():
    found = search_logs(LOGS * 30, service="payments")
    assert len(found["events"]) == 20
    assert found["summary"] == "Showing 20 of 30"


def test_no_matches():
    assert search_logs(LOGS, text="unicorn") == {
        "summary": "Showing 0 of 0",
        "events": [],
    }
