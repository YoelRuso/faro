"""Breaks the shop on purpose and repairs it.

    python3 lab.py small-pool    fault A: inventory runs out of connections
    python3 lab.py slow-bank     fault B: the bank is slow, plus a false clue
    python3 lab.py bad-catalog   fault C: some prices are negative
    python3 lab.py repair        back to normal
"""

import json
import subprocess
import sys
import time
from pathlib import Path

SHOP = Path(__file__).parent
DECOY_LEAD_SECONDS = 30  # how long before fault B its false clue appears

GOOD_PRICES = {1: 2000, 2: 900, 3: 4500, 4: 300, 5: 1200}
BAD_PRICES = GOOD_PRICES | {2: -900, 4: -300}


def compose(*arguments: str, stdin: str | None = None) -> None:
    subprocess.run(
        ["docker", "compose", *arguments], cwd=SHOP, input=stdin, text=True, check=True
    )


def deploy(service: str, fault: str | None = None) -> None:
    """Recreate one service, optionally with the settings of a fault."""
    files = ["-f", "compose.yaml"]
    if fault:
        files += ["-f", f"faults/{fault}.yaml"]
    compose(*files, "up", "-d", "--no-deps", service)


def import_catalog(prices: dict[int, int]) -> None:
    command = ["python", "import_catalog.py"]
    compose("exec", "-T", "inventory", *command, stdin=json.dumps(prices))


def small_pool() -> None:
    deploy("inventory", "small-pool")


def slow_bank() -> None:
    deploy("inventory", "decoy-deployment")
    time.sleep(DECOY_LEAD_SECONDS)
    # Not a deployment: a restart would leave connection errors in the logs.
    compose("exec", "-T", "bank", "touch", "/tmp/slow")


def bad_catalog() -> None:
    import_catalog(BAD_PRICES)


def repair() -> None:
    compose("exec", "-T", "bank", "rm", "-f", "/tmp/slow")
    deploy("inventory")
    import_catalog(GOOD_PRICES)


ACTIONS = {
    "small-pool": small_pool,
    "slow-bank": slow_bank,
    "bad-catalog": bad_catalog,
    "repair": repair,
}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ACTIONS:
        sys.exit(__doc__)
    ACTIONS[sys.argv[1]]()
