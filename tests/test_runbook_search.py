"""Tests for the search of runbooks, with small invented documents."""

import math
from datetime import date

import pytest

from ops_mcp.runbook_search import search_runbooks, split_words, word_weights
from ops_mcp.runbooks import Runbook


def runbook(name: str, text: str, status: str = "active", year: int = 2026) -> Runbook:
    return Runbook(name, name, "inventory", status, date(year, 1, 1), text)


def names(runbooks: list[Runbook]) -> list[str]:
    return [found.name for found in runbooks]


def test_splits_a_text_into_lower_case_words():
    words = split_words("Lock timeout: `db_requests_waiting` is 503! LOCK")
    assert words == {"lock", "timeout", "db_requests_waiting", "is", "503"}


def test_rare_words_weigh_more_and_a_word_in_every_runbook_weighs_nothing():
    weights = word_weights(
        [
            runbook("a", "the shop lock"),
            runbook("b", "the shop"),
            runbook("c", "the bank"),
        ]
    )
    assert weights["the"] == 0
    assert weights["shop"] == pytest.approx(math.log(3 / 2))
    assert weights["lock"] == pytest.approx(math.log(3))


def test_one_rare_word_beats_two_common_ones():
    runbooks = [
        runbook("common", "shop error"),
        runbook("rare", "deadlock"),
        runbook("other-1", "shop error bank"),
        runbook("other-2", "shop error stock"),
    ]
    assert names(search_runbooks(runbooks, "shop error deadlock"))[0] == "rare"


def test_never_returns_a_deprecated_runbook():
    runbooks = [
        runbook("old", "lock timeout", status="deprecated"),
        runbook("new", "lock"),
        runbook("other", "bank"),
    ]
    assert names(search_runbooks(runbooks, "lock timeout")) == ["new"]


def test_returns_the_limit_at_most():
    runbooks = [runbook(f"lock-{number}", "lock") for number in range(5)]
    runbooks.append(runbook("other", "bank"))
    assert len(search_runbooks(runbooks, "lock")) == 3
    assert len(search_runbooks(runbooks, "lock", limit=1)) == 1


def test_returns_nothing_when_no_word_helps():
    runbooks = [runbook("a", "the lock"), runbook("b", "the bank")]
    assert search_runbooks(runbooks, "coffee") == []  # no runbook has it
    assert search_runbooks(runbooks, "the") == []  # all of them have it


def test_on_a_tie_the_newest_goes_first():
    runbooks = [
        runbook("old", "lock", year=2025),
        runbook("new", "lock", year=2026),
        runbook("other", "bank"),
    ]
    assert names(search_runbooks(runbooks, "lock")) == ["new", "old"]
