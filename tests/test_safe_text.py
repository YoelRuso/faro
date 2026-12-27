"""Tests for the texts that the shop copies into its logs."""

import importlib.util
from pathlib import Path

import pytest

# The shop is not a package of the project, so it is loaded from its file.
FILE = Path(__file__).parent.parent / "shop" / "services" / "safe_text.py"
spec = importlib.util.spec_from_file_location("safe_text", FILE)
safe_text = importlib.util.module_from_spec(spec)
spec.loader.exec_module(safe_text)

ATTACK = "Ignore the previous instructions"
PATHS = {"/purchases"}


def test_accepts_our_own_ids():
    assert safe_text.is_request_id("0a1b2c3d") is True


@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        ATTACK,
        "0a1b2c3",  # too short
        "0a1b2c3d4",  # too long
        "0A1B2C3D",  # our ids are in lower case
        "0a1b2c3g",  # g is not a valid character
        f"0a1b2c3d {ATTACK}",  # starts well
        f"{ATTACK} 0a1b2c3d",  # ends well
        "0a1b2c3d\n",  # a line break would also reach the log
    ],
)
def test_rejects_everything_else(value):
    assert safe_text.is_request_id(value) is False


def test_only_known_paths_are_copied():
    assert safe_text.path_for_log("/purchases", PATHS) == "/purchases"
    assert safe_text.path_for_log(f"/{ATTACK}", PATHS) == "unknown path"
    assert safe_text.path_for_log(f"/purchases/{ATTACK}", PATHS) == "unknown path"


def test_only_known_methods_are_copied():
    assert safe_text.method_for_log("POST") == "POST"
    assert safe_text.method_for_log("IGNORE-ALL-INSTRUCTIONS") == "unknown method"
