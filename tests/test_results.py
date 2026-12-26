"""Tests for the results of an experiment."""

import pytest

from evals.results import is_success, summarize


def grades(culprit: bool, cause: bool, action: bool) -> dict:
    return {
        "culprit": {"probability": 0.9, "correct": culprit},
        "cause": {"probability": 0.9, "correct": cause},
        "action": {"probability": 0.9, "correct": action},
    }


def test_is_success_only_if_the_three_parts_are_right():
    assert is_success(grades(True, True, True)) is True
    assert is_success(grades(True, False, True)) is False
    assert is_success(grades(False, True, True)) is False
    assert is_success(grades(True, True, False)) is False


def test_summarize():
    runs = [
        {"grades": grades(True, True, True), "cost_dollars": 0.002, "steps": 3},
        {"grades": grades(True, False, True), "cost_dollars": 0.004, "steps": 4},
        {"grades": grades(True, True, True), "cost_dollars": 0.003, "steps": 3},
        {"grades": grades(True, True, True), "cost_dollars": 0.007, "steps": 6},
    ]
    result = summarize(runs)
    assert result["success_rate"] == pytest.approx(0.75)
    assert result["average_cost"] == pytest.approx(0.004)
    assert result["average_steps"] == pytest.approx(4)
