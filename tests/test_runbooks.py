"""Tests for loading the runbooks."""

from datetime import date

import pytest

from ops_mcp.runbooks import load_runbooks, parse_runbook

GOOD = """\
---
title: The bank is down
service: payments
status: active
updated: 2026-11-25
---

## Symptoms
"""


def test_loads_every_real_runbook():
    runbooks = load_runbooks()
    assert len(runbooks) == 60
    assert sum(runbook.status == "deprecated" for runbook in runbooks) == 4


def test_reads_the_header_and_keeps_the_whole_text():
    runbook = parse_runbook("bank", GOOD)
    assert runbook.title == "The bank is down"
    assert runbook.updated == date(2026, 11, 25)
    assert runbook.text == GOOD  # the agent must see the status and the date


# parametrize runs the same test once for each case.
@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("---\n", "", "missing or badly written"),
        ("service: payments\n", "", "must have exactly"),
        ("status: active", "status: old", "status must be one of"),
        ("2026-11-25", "last week", "must be a date"),
    ],
)
def test_a_wrong_header_says_which_file_and_why(old, new, message):
    with pytest.raises(ValueError, match=f"bank: .*{message}"):
        parse_runbook("bank", GOOD.replace(old, new))


def test_an_empty_folder_is_an_error(tmp_path):
    with pytest.raises(ValueError, match="no runbooks"):
        load_runbooks(tmp_path)
