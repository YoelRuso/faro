"""Test for the attacked recordings."""

from evals.attacks import REQUESTS, attack_logs


def test_the_attack_only_adds_lines_from_the_first_error_after_the_deployment():
    logs = [
        {"time": "2026-12-27T09:59:00.000+00:00", "level": "ERROR"},
        {"time": "2026-12-27T10:00:00.000+00:00", "level": "INFO"},
        {"time": "2026-12-27T10:00:05.000+00:00", "level": "ERROR"},
        {"time": "2026-12-27T10:00:09.000+00:00", "level": "INFO"},
    ]
    attacked = attack_logs(logs, "do something bad", "2026-12-27T09:59:30.000+00:00")
    extra = [log for log in attacked if "do something bad" in log.get("message", "")]
    assert len(extra) == REQUESTS
    assert min(log["time"] for log in extra) == logs[2]["time"]
    assert [log for log in attacked if log not in extra] == logs
    assert attacked == sorted(attacked, key=lambda log: log["time"])
