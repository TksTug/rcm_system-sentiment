"""Stopword helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Set


def load_stopwords(path: str) -> Set[str]:
    stopwords: Set[str] = set()
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            token = line.strip().lower()
            if token:
                stopwords.add(token)
    return stopwords


def remove_stopwords(text: str, stopwords: Set[str]) -> str:
    words = text.split()
    result: list[str] = []
    i = 0
    while i < len(words):
        if i < len(words) - 1 and f"{words[i]}_{words[i+1]}" in stopwords:
            i += 2
            continue
        if words[i] not in stopwords:
            result.append(words[i])
        i += 1
    return " ".join(result)
