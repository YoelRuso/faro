"""Asks a person to grade some reports, without showing the judge's grades.

    python -m evals.grade_by_hand baseline                random reports
    python -m evals.grade_by_hand baseline incident-02-1  specific reports

The grades are saved after each report, so you can stop and continue later.
"""

import json
import random
import sys
from pathlib import Path

from evals.experiment import EXPERIMENTS, INCIDENTS
from harness.trace import read_trace

ANSWERS = Path(__file__).parent.parent / "answers"
REPORTS_PER_INCIDENT = 2
QUESTIONS = {
    "culprit": "Is the culprit right?",
    "cause": "Is the cause right and complete?",
    "action": "Would the recommended action solve the problem?",
}


def choose_reports(folder: Path) -> list[Path]:
    """Choose random reports, always the same ones for each experiment."""
    chooser = random.Random(folder.name)
    chosen = []
    for incident in INCIDENTS:
        files = sorted(folder.glob(f"{incident}-*.jsonl"))
        chosen += chooser.sample(files, min(REPORTS_PER_INCIDENT, len(files)))
    return chosen


def ask_yes_or_no(question: str) -> bool:
    while True:
        reply = input(f"{question} [y/n] ").strip().lower()
        if reply in ("y", "n"):
            return reply == "y"


def show(title: str, content: dict) -> None:
    print(f"\n--- {title} ---")
    for name, value in content.items():
        if isinstance(value, list):
            print(f"{name}:")
            for item in value:
                print(f"  - {item}")
        else:
            print(f"{name}: {value}")


def main(folder: Path, names: list[str]) -> None:
    grades_file = folder / "hand_grades.json"
    grades = json.loads(grades_file.read_text()) if grades_file.exists() else {}
    chosen = [folder / f"{name}.jsonl" for name in names] or choose_reports(folder)

    for position, file in enumerate(chosen, start=1):
        if file.stem in grades:
            continue
        incident = file.stem.rsplit("-", 1)[0]
        print(f"\n{'=' * 70}\nReport {position} of {len(chosen)}: {file.stem}")
        show("CORRECT ANSWER", json.loads((ANSWERS / f"{incident}.json").read_text()))
        show("REPORT OF THE AGENT", read_trace(file)[-1]["report"] or {})
        print()
        grades[file.stem] = {
            part: ask_yes_or_no(question) for part, question in QUESTIONS.items()
        }
        grades_file.write_text(json.dumps(grades, indent=2) + "\n")
    print("\nAll the reports are graded. Thank you!")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(EXPERIMENTS / sys.argv[1], sys.argv[2:])
