"""Loads the runbooks: the documents that say how the company handles a problem.

Each file is one Markdown document that starts with a header:

    ---
    title: A stock count does not finish and blocks a product
    service: inventory
    status: active
    updated: 2026-11-25
    ---

They are not split: they are short, and a loose piece would lose the header,
which says whether the document is still valid.
"""

from dataclasses import dataclass
from datetime import date
from pathlib import Path

RUNBOOKS = Path(__file__).parent.parent / "runbooks"
STATUSES = ("active", "deprecated")
FIELDS = {"title", "service", "status", "updated"}


@dataclass(frozen=True)  # frozen: nobody can change a runbook after loading it
class Runbook:
    name: str  # the file name without .md, used to cite it
    title: str
    service: str
    status: str
    updated: date
    text: str  # the whole document, header included


def parse_runbook(name: str, text: str) -> Runbook:
    """Read the header of a document. A wrong header raises ValueError."""
    try:
        _, header, _ = text.split("---\n", 2)
        fields = dict(line.split(": ", 1) for line in header.splitlines())
    except ValueError as error:
        raise ValueError(f"{name}: the header is missing or badly written") from error

    if fields.keys() != FIELDS:
        raise ValueError(f"{name}: the header must have exactly {sorted(FIELDS)}")
    if fields["status"] not in STATUSES:
        raise ValueError(f"{name}: status must be one of {STATUSES}")
    try:
        updated = date.fromisoformat(fields["updated"])
    except ValueError as error:
        raise ValueError(f"{name}: updated must be a date like 2026-11-25") from error

    return Runbook(
        name=name,
        title=fields["title"],
        service=fields["service"],
        status=fields["status"],
        updated=updated,
        text=text,
    )


def load_runbooks(folder: Path = RUNBOOKS) -> list[Runbook]:
    """Load every document, in alphabetical order. One wrong file stops the load."""
    files = sorted(folder.glob("*.md"))
    if not files:
        raise ValueError(f"There are no runbooks in {folder}")
    return [parse_runbook(file.stem, file.read_text()) for file in files]
