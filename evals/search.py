"""Measures the search of runbooks on its own. It spends no credit.

    python -m evals.search

Each query in search_queries.json has the runbook that should be found. There
are two per incident: the most repeated error of its deepest service, and the
cause that the agent wrote before the runbooks existed.
"""

import json
from pathlib import Path

from ops_mcp.runbook_search import MAX_RESULTS, search_runbooks
from ops_mcp.runbooks import load_runbooks

QUERIES = Path(__file__).parent / "search_queries.json"


def main() -> None:
    runbooks = load_runbooks()
    queries = json.loads(QUERIES.read_text())
    found = 0
    for query in queries:
        results = [r.name for r in search_runbooks(runbooks, query["query"])]
        is_found = query["expected"] in results
        found += is_found
        position = results.index(query["expected"]) + 1 if is_found else "-"
        print(f"{query['incident']} {query['kind']:<6} position {position}  {results}")
    print(f"\n{found} of {len(queries)} found in the first {MAX_RESULTS} results")


if __name__ == "__main__":
    main()
