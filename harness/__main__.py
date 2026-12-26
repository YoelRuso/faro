"""Investigates a recorded incident with the real model. It spends credit.

    python -m harness incident-01
"""

import asyncio
import json
import sys

from anthropic import AsyncAnthropic

from harness.runner import new_trace_file, run_incident
from harness.trace import Trace

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    trace = Trace(new_trace_file(sys.argv[1]))
    outcome = asyncio.run(run_incident(sys.argv[1], AsyncAnthropic(), trace))
    print(f"Status: {outcome.status} {outcome.reason}")
    print(f"Steps: {outcome.steps}   Cost: {outcome.cost_dollars:.4f} dollars")
    print(json.dumps(outcome.report, indent=2, ensure_ascii=False))
    print(f"\nSee every step with: python -m harness.show_trace {trace.file}")
