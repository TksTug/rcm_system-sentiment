"""Handle Vietnamese negation patterns."""

from __future__ import annotations

from typing import Iterable, Sequence


def process_negations(
    text: str,
    negation_prefixes: Iterable[str],
    negative_indicators: Iterable[str],
) -> str:
    words: Sequence[str] = text.split()
    prefixes = set(negation_prefixes)
    indicators = set(negative_indicators)

    result: list[str] = []
    i = 0

    while i < len(words):
        if i + 2 < len(words) and words[i] == "không" and words[i + 1] == "có":
            result.append(f"{words[i]}_{words[i+1]}_{words[i+2]}")
            i += 3
        elif (
            i + 2 < len(words)
            and words[i] in prefixes
            and words[i + 1] in indicators
        ):
            result.append(f"{words[i]}_{words[i+1]}_{words[i+2]}")
            i += 3
        elif i + 1 < len(words) and words[i] in prefixes:
            result.append(f"{words[i]}_{words[i+1]}")
            i += 2
        elif i + 1 < len(words) and words[i] in indicators:
            result.append(f"{words[i]}_{words[i+1]}")
            i += 2
        else:
            result.append(words[i])
            i += 1

    return " ".join(result)
