"""Finds the runbooks that talk about the same things as a query.

Rare words count more than common ones: "timeout" says a lot about a document,
"to" says nothing. This weight is called IDF (inverse document frequency).
"""

import math
import re

from ops_mcp.runbooks import Runbook

MAX_RESULTS = 3


def split_words(text: str) -> set[str]:
    """Return the different words of a text, in lower case.

    Only letters, digits and _ belong to a word, so "Lock timeout: 503!" gives
    {"lock", "timeout", "503"}, and "db_requests_waiting" is a single word.
    """
    return set(word.lower() for word in re.findall(r"\w+", text))


def word_weights(runbooks: list[Runbook]) -> dict[str, float]:
    """Return the weight of every word that appears in the runbooks.

    weight = log(number of runbooks / runbooks that contain the word)
    """
    # Split each text only once: doing it again for every word took 11 seconds.
    texts = [split_words(r.text) for r in runbooks]
    return {
        word: math.log(len(texts) / sum(word in text for text in texts))
        for text in texts
        for word in text
    }


def search_runbooks(
    runbooks: list[Runbook], query: str, limit: int = MAX_RESULTS
) -> list[Runbook]:
    """Return the best runbooks for a query, best first.

    The score of a runbook is the sum of the weights of the query words that it
    contains. Deprecated runbooks are never returned, and neither are those with
    a score of 0, so the list can be empty. On a tie, the newest goes first.
    """
    weights = word_weights(runbooks)
    query_words = split_words(query)
    scored_runbooks = [
        (r, sum(weights.get(word, 0) for word in split_words(r.text) & query_words))
        for r in runbooks
        if r.status != "deprecated"
    ]
    scored_runbooks.sort(key=lambda x: (x[1], x[0].updated), reverse=True)
    return [r for r, score in scored_runbooks[:limit] if score > 0]
